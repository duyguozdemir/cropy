#!/usr/bin/env python3
"""Cropy library tool. Python 3.9+, no dependencies.

  python3 scripts/cropy.py list
  python3 scripts/cropy.py install --bundle manual-qa [--dest DIR] [--dry-run]
  python3 scripts/cropy.py validate
  python3 scripts/cropy.py build [--check]
"""
import argparse
import json
import re
import shutil
import sys
from pathlib import Path

CATEGORIES = {"plan": "Plan", "verify": "Verify", "automate": "Automate"}
RISKS = {
    "read-only": "Only reads what you give it and replies with text",
    "writes-files": "May also save files, such as a CSV",
    "runs-code": "May also create or edit code and run tests",
}
NAME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
START, END = "<!-- skills:start -->", "<!-- skills:end -->"


def frontmatter(text):
    """Read the small YAML subset Cropy uses: key: value, plus one nested map."""
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not match:
        raise ValueError("missing frontmatter")
    data, parent = {}, None
    for line in match[1].splitlines():
        if not line.strip():
            continue
        key, sep, value = line.strip().partition(":")
        if not sep:
            raise ValueError(f"cannot read frontmatter line: {line!r}")
        value = value.strip().strip('"')
        if line.startswith("  "):
            if parent is None:
                raise ValueError(f"unexpected indentation: {line!r}")
            data[parent][key] = value
        elif value:
            data[key], parent = value, None
        else:
            data[key], parent = {}, key
    return data, match[2]


def load(root):
    """Return (skills, errors)."""
    skills, errors = [], []
    for folder in sorted(p for p in (root / "skills").iterdir() if p.is_dir()):
        where = f"skills/{folder.name}"
        path = folder / "SKILL.md"
        if not path.is_file():
            errors.append(f"{where}: SKILL.md is missing")
            continue
        try:
            data, body = frontmatter(path.read_text(encoding="utf-8"))
        except ValueError as error:
            errors.append(f"{where}: {error}")
            continue
        meta = data.get("metadata") or {}
        description = data.get("description", "")
        if data.get("name") != folder.name:
            errors.append(f"{where}: name must match the folder")
        if not NAME.fullmatch(folder.name) or len(folder.name) > 64:
            errors.append(f"{where}: use kebab-case, at most 64 characters")
        if not description or len(description) > 1024:
            errors.append(f"{where}: description must have 1-1024 characters")
        elif "Use when" not in description:
            errors.append(f"{where}: description must say 'Use when ...'")
        if meta.get("category") not in CATEGORIES:
            errors.append(f"{where}: category must be one of {', '.join(CATEGORIES)}")
        if meta.get("risk") not in RISKS:
            errors.append(f"{where}: risk must be one of {', '.join(RISKS)}")
        for ref in sorted(set(re.findall(r"references/[\w./-]+\.md", body))):
            if not (folder / ref).is_file():
                errors.append(f"{where}: {ref} does not exist")
        for ref in sorted((folder / "references").glob("*.md")):
            if f"references/{ref.name}" not in body:
                errors.append(f"{where}: references/{ref.name} is never mentioned")
        skills.append({
            "id": folder.name,
            "path": where,
            "category": meta.get("category", ""),
            "risk": meta.get("risk", ""),
            "tags": [t.strip() for t in meta.get("tags", "").split(",") if t.strip()],
            "description": description,
        })
    return skills, errors


def read(root, name):
    return json.loads((root / "data" / name).read_text(encoding="utf-8"))


def check(root):
    skills, errors = load(root)
    known = {s["id"] for s in skills}
    bundles, workflows = read(root, "bundles.json"), read(root, "workflows.json")
    for kind, items in (("bundle", bundles), ("workflow", workflows)):
        ids = [i["id"] for i in items]
        errors += [f"{kind} {i}: duplicate id" for i in sorted(set(ids)) if ids.count(i) > 1]
        for item in items:
            used = item["skills"] if kind == "bundle" else [s["skill"] for s in item["steps"]]
            errors += [f"{kind} {item['id']}: unknown skill {u}" for u in used if u and u not in known]
    return skills, bundles, workflows, errors


def short(description):
    return description.split(" Use when")[0]


def table(skills, prefix):
    rows = ["| Skill | Stage | What it does | Risk |", "|---|---|---|---|"]
    order = list(CATEGORIES)
    for s in sorted(skills, key=lambda s: (order.index(s["category"]), s["id"])):
        rows.append(f"| [{s['id']}]({prefix}{s['path']}/SKILL.md) | {CATEGORIES[s['category']]} "
                    f"| {short(s['description'])} | `{s['risk']}` |")
    return "\n".join(rows)


def render(root, skills, bundles, workflows):
    note = "<!-- Generated by scripts/cropy.py build. Do not edit. -->\n\n"
    link = lambda i, prefix="": f"[{i}]({prefix}skills/{i}/SKILL.md)"
    catalog = f"# Cropy catalog\n\n{note}{len(skills)} skills.\n\n{table(skills, '')}\n\n## Risk levels\n\n"
    catalog += "\n".join(f"- `{k}`: {v}" for k, v in RISKS.items()) + "\n\n## Bundles\n\n"
    catalog += "| Bundle | Best for | Skills |\n|---|---|---|\n"
    catalog += "\n".join(f"| `{b['id']}` | {b['for']} | {', '.join(map(link, b['skills']))} |" for b in bundles)
    catalog += "\n\nOrdered playbooks are in [docs/workflows.md](docs/workflows.md).\n"

    flows = f"# Workflows\n\n{note}Each step hands its result to the next one. Review the output before you go on.\n"
    for w in workflows:
        flows += f"\n## {w['name']}\n\n{w['goal']}\n\n"
        for n, step in enumerate(w["steps"], 1):
            who = link(step["skill"], "../") if step["skill"] else "You"
            flows += f"{n}. **{who}**: {step['do']}\n"
            if step.get("prompt"):
                flows += f"   > {step['prompt']}\n"

    readme = (root / "README.md").read_text(encoding="utf-8")
    if START not in readme or END not in readme:
        raise SystemExit(f"README.md needs the markers {START} and {END}")
    head, tail = readme.split(START)[0], readme.split(END)[1]
    return {
        "skills_index.json": json.dumps(skills, indent=2, ensure_ascii=False) + "\n",
        "CATALOG.md": catalog,
        "docs/workflows.md": flows,
        "README.md": f"{head}{START}\n{table(skills, '')}\n{END}{tail}",
    }


def install(root, chosen, dest, dry_run, force):
    targets = [(root / "skills" / s, dest / s) for s in chosen]
    clash = [t.name for _, t in targets if t.exists()]
    if clash and not force:
        print(f"Already in {dest}: {', '.join(clash)}\nNothing was changed. Use --force to replace them.",
              file=sys.stderr)
        return 1
    for source, target in targets:
        print(f"{'would install' if dry_run else 'installed'} {target}")
        if not dry_run:
            if target.exists():
                shutil.rmtree(target)
            shutil.copytree(source, target)
    return 0


def main(argv=None, root=Path(__file__).resolve().parent.parent):
    parser = argparse.ArgumentParser(description="Cropy library tool")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list", help="show skills and bundles")
    sub.add_parser("validate", help="check skills, bundles and workflows")
    build = sub.add_parser("build", help="regenerate the catalog files")
    build.add_argument("--check", action="store_true", help="fail if the files are out of date")
    inst = sub.add_parser("install", help="copy skills into an agent's skills folder")
    what = inst.add_mutually_exclusive_group(required=True)
    what.add_argument("--all", action="store_true")
    what.add_argument("--bundle")
    what.add_argument("--skill", nargs="+")
    inst.add_argument("--dest", type=Path, default=Path.home() / ".claude" / "skills",
                      help="default: ~/.claude/skills")
    inst.add_argument("--dry-run", action="store_true")
    inst.add_argument("--force", action="store_true", help="replace skills that are already there")
    args = parser.parse_args(argv)

    skills, bundles, workflows, errors = check(root)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    if args.command == "validate":
        print(f"OK: {len(skills)} skills, {len(bundles)} bundles, {len(workflows)} workflows")
    elif args.command == "list":
        for s in skills:
            print(f"{s['id']:<24}{s['category']:<10}{s['risk']}")
        for b in bundles:
            print(f"\nbundle {b['id']}: {', '.join(b['skills'])}", end="")
        print()
    elif args.command == "build":
        stale = [n for n, text in render(root, skills, bundles, workflows).items()
                 if not (root / n).is_file() or (root / n).read_text(encoding="utf-8") != text]
        if args.check:
            if stale:
                print(f"Out of date: {', '.join(stale)}\nRun: python3 scripts/cropy.py build", file=sys.stderr)
            return 1 if stale else 0
        for name, text in render(root, skills, bundles, workflows).items():
            (root / name).write_text(text, encoding="utf-8", newline="\n")
        print(f"Updated: {', '.join(stale) or 'nothing, already up to date'}")
    else:
        known = {s["id"] for s in skills}
        by_id = {b["id"]: b["skills"] for b in bundles}
        if args.bundle and args.bundle not in by_id:
            print(f"Unknown bundle. Choose from: {', '.join(by_id)}", file=sys.stderr)
            return 1
        chosen = sorted(known) if args.all else by_id[args.bundle] if args.bundle else args.skill
        unknown = [c for c in chosen if c not in known]
        if unknown:
            print(f"Unknown skill: {', '.join(unknown)}", file=sys.stderr)
            return 1
        return install(root, chosen, args.dest.expanduser(), args.dry_run, args.force)
    return 0


if __name__ == "__main__":
    sys.exit(main())
