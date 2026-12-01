#!/usr/bin/env python3
import datetime
import os
import sys

TEMPLATES = [
    ("AGENTS.md", "AGENTS.md.template"),
    ("docs/index.md", "index.md.template"),
    ("docs/architecture/system-baseline.md", "system-baseline.md.template"),
    ("docs/architecture/module-boundaries.md", "module-boundaries.md.template"),
]

DIRS = [
    "docs/requirements",
    "docs/design",
    "docs/plans",
    "docs/audits",
    "docs/logs",
    "docs/bugs",
    "docs/discussions",
    "docs/skills",
    "docs/context",
    "docs/backlog",
]


def main():
    root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
    if os.path.exists(root) and not os.path.isdir(root):
        print("not a directory:", root)
        return 2
    os.makedirs(root, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    template_dir = os.path.join(os.path.dirname(here), "references", "templates")
    project = os.path.basename(root)
    today = datetime.date.today().isoformat()

    for rel in DIRS:
        path = os.path.join(root, rel)
        os.makedirs(path, exist_ok=True)
        keep = os.path.join(path, ".gitkeep")
        if not os.path.exists(keep):
            open(keep, "w").close()

    for dest_rel, tpl_name in TEMPLATES:
        dest = os.path.join(root, dest_rel)
        if os.path.exists(dest):
            print("skip existing:", dest_rel)
            continue
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(os.path.join(template_dir, tpl_name), encoding="utf-8") as f:
            text = f.read()
        text = text.replace("{{PROJECT}}", project).replace("{{DATE}}", today)
        with open(dest, "w", encoding="utf-8") as f:
            f.write(text)
        print("create:", dest_rel)
    return 0


if __name__ == "__main__":
    sys.exit(main())
