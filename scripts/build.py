#!/usr/bin/env python3
"""Build self-contained AI packets and a reproducible, allowlisted release ZIP."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/natebking/pm-case-studies"


def read(path):
    return (ROOT / path).read_text(encoding="utf-8").strip()


def portable(text, origin):
    """Convert local Markdown links to canonical web links for standalone uploads."""
    def replace(match):
        label, target = match.groups()
        if "://" in target or target.startswith(("#", "mailto:")):
            return match.group(0)
        file, sep, anchor = target.partition("#")
        resolved = (ROOT / origin / file).resolve().relative_to(ROOT).as_posix()
        return f"[{label}]({REPO}/blob/main/{resolved}{sep}{anchor})"
    return re.sub(r"\[([^\]]*)\]\(([^)]+)\)", replace, text)


def source_notes(sources):
    blocks = ["# Public source notes", "These are original factual summaries, not copies of the linked works."]
    for s in sources:
        blocks.append(f"## [{s['id']}] {s['title']}\n\n"
                      f"Publisher: {s['publisher']} · Published: {s['published']} · Accessed: {s['accessed']}\n\n"
                      f"[Open source]({s['url']})\n\nLocator: {s['locator']}\n\n"
                      + "\n".join(f"- {fact}" for fact in s['supports'])
                      + f"\n\nLimits: {s['limitations']}")
    return "\n\n".join(blocks)


def outputs():
    packets = {}
    catalog = []
    for folder in sorted((ROOT / "cases").iterdir()):
        if not folder.is_dir():
            continue
        meta = json.loads((folder / "case.json").read_text())
        sources = json.loads((folder / "sources.json").read_text())
        slug = meta["id"]
        catalog.append(meta)
        base = folder.relative_to(ROOT).as_posix()
        header = (f"# {meta['title']} — learner packet\n\n"
                  f"Case: {slug} · Version: {meta['version']} · Evidence cutoff: {meta['evidence_cutoff']}\n\n"
                  "Original public-source teaching simulation. Synthetic inputs are labeled. "
                  "Upload this file alone for your first attempt.\n\n"
                  "Suggested first message: Run this case as my coach. Follow the coaching "
                  "instructions, ask one question at a time, and wait for my answer.")
        sections = [header, read("prompts/coach.md"), portable(read(f"{base}/learner.md"), base),
                    source_notes([s for s in sources if s["phase"] == "decision"]),
                    read("docs/RUBRIC.md"), read("templates/decision-memo.md"),
                    read("templates/session-record.md")]
        attribution = (f"PM Case Studies contributors · [Repository]({REPO}) · "
                       "[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). "
                       "Third-party sources retain their own rights. AI-assisted educational content; "
                       "not peer-reviewed or company endorsed.")
        packets[f"practice/{slug}-learner.md"] = "\n\n---\n\n".join(sections + [attribution]) + "\n"
        facilitator = [f"# {meta['title']} — facilitator packet\n\n"
                       f"Case: {slug} · Version: {meta['version']}\n\n"
                       "SPOILERS. Use after the learner has submitted a recommendation, or for facilitation. "
                       "The learner brief and its evidence remain in the separate learner packet.",
                       portable(read(f"{base}/facilitator.md"), base), source_notes(sources),
                       read("docs/RUBRIC.md"), attribution]
        packets[f"practice/{slug}-facilitator.md"] = "\n\n---\n\n".join(facilitator) + "\n"
    generator = ["# AI quiz generator — standalone packet\n\n"
                 f"Repository edition: {read('VERSION')}. Upload this file to your AI to generate "
                 "fresh cases and quiz one learner. No existing case or private course is required.",
                 portable(read("prompts/generate-quiz.md"), "prompts"),
                 portable(read("docs/SOURCE-POLICY.md"), "docs"),
                 read("docs/RUBRIC.md"), read("templates/session-record.md"),
                 f"PM Case Studies contributors · [Repository]({REPO}) · "
                 "[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). "
                 "AI-assisted educational instructions; assessment is provisional."]
    packets["practice/quiz-generator.md"] = "\n\n---\n\n".join(generator) + "\n"
    packets["catalog.json"] = json.dumps(catalog, indent=2, ensure_ascii=False) + "\n"
    return packets


def archive():
    version = read("VERSION")
    names = {"README.md", "AGENTS.md", "CONTRIBUTING.md", "LICENSE", "VERSION", "CHANGELOG.md", "catalog.json"}
    for pattern in ("LICENSES/*.txt", "docs/*.md", "prompts/*.md", "templates/*.md",
                    "scripts/*.py", "cases/*/*.md", "cases/*/*.json", "practice/*.md"):
        names.update(p.relative_to(ROOT).as_posix() for p in ROOT.glob(pattern) if p.is_file())
    payload = {name: (ROOT / name).read_bytes() for name in sorted(names)}
    manifest = {"version": version, "algorithm": "SHA-256", "files":
                {name: hashlib.sha256(body).hexdigest() for name, body in payload.items()}}
    payload["MANIFEST.json"] = (json.dumps(manifest, indent=2) + "\n").encode()
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    target = dist / f"pm-case-studies-{version}.zip"
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for name, body in sorted(payload.items()):
            info = zipfile.ZipInfo(f"pm-case-studies-{version}/{name}", date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            z.writestr(info, body)
    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    target.with_suffix(".zip.sha256").write_text(f"{digest}  {target.name}\n")
    print(f"Built {target.relative_to(ROOT)} ({len(payload)} files)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if committed packets are stale")
    parser.add_argument("--archive", action="store_true", help="Also build a complete versioned ZIP")
    args = parser.parse_args()
    if args.check and args.archive:
        parser.error("--check and --archive are separate operations")
    expected = outputs()
    stale = []
    for name, body in expected.items():
        path = ROOT / name
        if args.check:
            if not path.is_file() or path.read_text() != body:
                stale.append(name)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(body, encoding="utf-8")
    extras = [p for p in (ROOT / "practice").glob("*.md") if p.relative_to(ROOT).as_posix() not in expected]
    if stale or extras:
        print("Generated packets differ: " + ", ".join(stale + [str(p.relative_to(ROOT)) for p in extras]))
        return 1
    print(f"{'Verified' if args.check else 'Built'} {len(expected) - 1} packets and catalog.json")
    if args.archive:
        archive()
    return 0


if __name__ == "__main__":
    sys.exit(main())
