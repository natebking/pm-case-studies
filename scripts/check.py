#!/usr/bin/env python3
"""Check case structure, citations, chronology, and local links (stdlib only)."""
import datetime as dt
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[1]
SOURCE_ID = re.compile(r"\[([A-Z]{2,5}-\d{2})\]")
CASE_KEYS = {"id", "title", "version", "difficulty", "estimated_minutes",
             "decision_date", "evidence_cutoff", "learning_objectives", "tags"}
SOURCE_KEYS = {"id", "title", "publisher", "url", "published", "accessed",
               "locator", "supports", "limitations", "phase"}
SKIP_DIRS = (".git", "dist", "my-practice", "__pycache__", ".venv")
# Path alternatives are bracketed so this file does not match its own pattern.
LOCAL_OR_SECRET = re.compile(r"/Users[/]|/home[/]|gh[pousr]_[A-Za-z0-9]{20,}")


def validate(root=ROOT):
    errors = []

    def require(condition, message):
        if not condition:
            errors.append(message)

    def date(value, label):
        try:
            return dt.date.fromisoformat(value)
        except (ValueError, TypeError):
            errors.append(f"{label}: expected ISO date, got {value!r}")
            return None

    case_dirs = sorted(p for p in (root / "cases").iterdir() if p.is_dir())
    require(bool(case_dirs), "No cases found")
    all_ids = set()
    for folder in case_dirs:
        label = folder.name
        required = ["case.json", "learner.md", "facilitator.md", "sources.json", "sources.md"]
        missing = [f for f in required if not (folder / f).is_file()]
        require(not missing, f"{label}: missing {missing}")
        if missing:
            continue
        try:
            meta = json.loads((folder / "case.json").read_text())
            sources = json.loads((folder / "sources.json").read_text())
        except (ValueError, OSError) as exc:
            errors.append(f"{label}: {exc}")
            continue
        if not isinstance(meta, dict) or not isinstance(sources, list):
            errors.append(f"{label}: metadata must be object and sources must be array")
            continue
        require(CASE_KEYS <= meta.keys(), f"{label}: missing metadata keys {CASE_KEYS - meta.keys()}")
        require(meta.get("id") == label, f"{label}: id must match directory")
        require(meta.get("id") not in all_ids, f"{label}: duplicate id")
        all_ids.add(meta.get("id"))
        cutoff = date(meta.get("evidence_cutoff"), f"{label} cutoff")
        decision = date(meta.get("decision_date"), f"{label} decision date")
        if cutoff and decision:
            require(cutoff <= decision, f"{label}: evidence cutoff after decision")
        for key in ("learning_objectives", "tags"):
            require(isinstance(meta.get(key), list) and bool(meta.get(key)), f"{label}: empty {key}")
        ids = set()
        outcomes = set()
        decision_count = 0
        readable = (folder / "sources.md").read_text()
        for source in sources:
            if not isinstance(source, dict):
                errors.append(f"{label}: source must be an object")
                continue
            sid = source.get("id", "MISSING")
            prefix = f"{label}/{sid}"
            require(SOURCE_KEYS <= source.keys(), f"{prefix}: missing source fields")
            require(bool(re.fullmatch(r"[A-Z]{2,5}-\d{2}", sid)), f"{prefix}: malformed source ID")
            require(sid not in ids, f"{prefix}: duplicate source ID")
            ids.add(sid)
            require(sid in readable, f"{prefix}: absent from readable source notes")
            url = source.get("url", "")
            require(urlparse(url).scheme == "https" and bool(urlparse(url).netloc), f"{prefix}: invalid HTTPS URL")
            require(url in readable, f"{prefix}: URL absent from readable source notes")
            require(source.get("phase") in ("decision", "outcome"), f"{prefix}: invalid phase")
            require(isinstance(source.get("supports"), list) and bool(source.get("supports")), f"{prefix}: missing supported facts")
            for field in ("title", "publisher", "locator", "limitations"):
                require(isinstance(source.get(field), str) and bool(source.get(field).strip()), f"{prefix}: empty {field}")
            accessed = date(source.get("accessed"), f"{prefix} accessed")
            published = date(source.get("published"), f"{prefix} published") if source.get("published") != "unknown" else None
            if published and accessed:
                require(published <= accessed, f"{prefix}: publication after access")
            if source.get("phase") == "decision":
                decision_count += 1
                require(published is not None, f"{prefix}: unknown date cannot establish decision-time availability")
                if published and cutoff:
                    require(published <= cutoff, f"{prefix}: source is later than cutoff")
            else:
                outcomes.add(sid)
        require(decision_count >= 4, f"{label}: needs at least four decision-time sources")
        for name, minimum in (("learner.md", 1200), ("facilitator.md", 800)):
            body = (folder / name).read_text()
            cited = set(SOURCE_ID.findall(body))
            require(not (cited - ids), f"{label}/{name}: unresolved source IDs {cited - ids}")
            require(len(body.split()) >= minimum, f"{label}/{name}: needs substantive brief ({minimum}+ words)")
            if name == "learner.md":
                require(not cited & outcomes, f"{label}: learner cites outcome sources {cited & outcomes}")
                require(len(cited) >= 4, f"{label}: learner must cite four sources")
                require(body.lower().count("exhibit") >= 3, f"{label}: missing exhibits")
                require("exercise assumption" in body.lower(), f"{label}: missing assumption labels")
        packet = root / "practice" / f"{label}-learner.md"
        if packet.is_file():
            body = packet.read_text()
            for source in sources:
                if source.get("phase") == "outcome":
                    require(source["id"] not in body and source["url"] not in body,
                            f"{label}: outcome source leaked into learner packet: {source['id']}")

    # Local-path and token scan covers every text file, not only Markdown.
    for path in root.rglob("*"):
        if not path.is_file() or any(part in SKIP_DIRS for part in path.relative_to(root).parts):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        require(not LOCAL_OR_SECRET.search(text), f"{path.relative_to(root)}: possible local path or secret")

    # File targets only; heading anchors and external URLs require editorial review.
    for path in root.rglob("*.md"):
        if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
            continue
        text = path.read_text()
        for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", text):
            target = target.strip("<>").split("#", 1)[0]
            if not target or urlparse(target).scheme:
                continue
            require((path.parent / unquote(target)).is_file(), f"{path.relative_to(root)}: missing link target {target}")
    return errors


if __name__ == "__main__":
    findings = validate()
    if findings:
        print("Validation failed:\n" + "\n".join(f"- {e}" for e in findings))
        sys.exit(1)
    print("PASS: case structure, source IDs, chronology, and local file links")
