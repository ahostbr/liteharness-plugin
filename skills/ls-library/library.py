"""Every skill, command and agent type on this machine, also those that are not in Claude's own list.

    python library.py                 names, grouped
    python library.py react review    the best matches, with description and path
    python library.py --root <dir>    also look in <dir>/.claude (another project)

Reads the files each time. There is no catalog that can go stale.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SECTIONS = {
    "listed": "In Claude's list",
    "typed": "Started by the user with /name",
    "library": "Library: in no list, open them by path",
}


def frontmatter(text: str) -> dict[str, str]:
    """Flat `key: value` pairs; a `>` or `|` block is joined to one line."""
    m = re.match(r"---\r?\n(.*?)\r?\n---", text, re.S)
    out: dict[str, str] = {}
    key = None
    for line in m[1].splitlines() if m else ():
        pair = re.match(r"([A-Za-z_-]+):\s*(.*)", line)
        if pair:
            key = pair[1]
            out[key] = "" if re.fullmatch(r"[>|][+-]?", pair[2]) else pair[2].strip().strip("\"'")
        elif key and line.startswith((" ", "\t")):
            out[key] = f"{out[key]} {line.strip()}".strip()
    return out


def first_line(text: str) -> str:
    body = re.sub(r"\A---.*?\n---", "", text, flags=re.S)
    return next((l.strip() for l in body.splitlines() if l.strip() and not l.lstrip().startswith(("#", "<!--"))), "")


def setting(key: str) -> dict:
    try:
        return json.loads((Path.home() / ".claude/settings.json").read_text(encoding="utf-8")).get(key) or {}
    except (OSError, ValueError):
        return {}


def entry(path: Path, kind: str, source: str, own: dict[str, str]) -> dict[str, str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    fm = frontmatter(text)
    folder = path.parent.name if path.name == "SKILL.md" else path.stem
    name = fm.get("name") or folder
    flag = lambda key: fm.get(key, "").lower()
    if kind == "agent":
        section = "library" if "library" in path.parts else "listed"
    elif flag("disable-model-invocation") == "true":
        section = "library" if flag("user-invocable") == "false" else "typed"
    else:
        section = {"off": "library", "user-invocable-only": "typed"}.get(own.get(folder, own.get(name, "")), "listed")
    return {"name": name, "kind": kind, "source": source, "section": section,
            "description": fm.get("description") or first_line(text), "path": str(path)}


def claude_dir(root: Path, source: str, own: dict[str, str]) -> list[dict[str, str]]:
    found = [entry(p, "skill", source, own) for p in sorted(root.glob("skills/*/SKILL.md"))]
    found += [entry(p, "command", source, own) for p in sorted(root.glob("commands/**/*.md"))]
    for folder in ("agents", "library/agents"):
        found += [entry(p, "agent", source, own) for p in sorted((root / folder).glob("*.md"))]
    return found


def installed_plugins() -> list[tuple[str, Path, bool]]:
    try:
        data = json.loads((Path.home() / ".claude/plugins/installed_plugins.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return []
    on = setting("enabledPlugins")
    return [(name.split("@")[0], Path(row["installPath"]), on.get(name) is not False) for name, rows in (data.get("plugins") or {}).items()
            for row in (rows if isinstance(rows, list) else [rows]) if row.get("installPath")]


def collect(roots: list[Path]) -> list[dict[str, str]]:
    plugin = HERE.parents[1]
    mine = setting("skillOverrides")
    places = [("liteharness", plugin, {}, True), ("user", Path.home() / ".claude", mine, True), ("project", Path.cwd() / ".claude", mine, True)]
    places += [(name, path, {}, on) for name, path, on in installed_plugins() if name != "liteharness"]
    places += [(root.name, root / ".claude", {}, False) for root in roots]
    seen: set[str] = set()
    out = []
    for source, root, own, loaded in places:
        for item in claude_dir(root, source, own):
            if not loaded:
                item["section"] = "library"
            key = str(Path(item["path"]).resolve()).lower()
            if key not in seen:
                seen.add(key)
                out.append(item)
    return out


def search(items: list[dict[str, str]], words: list[str]) -> list[dict[str, str]]:
    def score(item: dict[str, str]) -> int:
        name, rest = item["name"].lower(), item["description"].lower()
        return sum(10 * (w == name or f"ls-{w}" == name) + 3 * (w in name) + (w in rest) for w in words)

    ranked = sorted(((score(i), i) for i in items), key=lambda pair: (-pair[0], pair[1]["name"]))
    return [i for points, i in ranked if points]


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("words", nargs="*", help="what to look for")
    parser.add_argument("--root", action="append", type=Path, default=[], help="another project folder to include")
    args = parser.parse_args()
    items = collect(args.root)
    if not items:
        print("Nothing found. That is a fault of the search, not an answer: check that ~/.claude or the plugin folder exists.")
        return 1
    if args.words:
        hits = search(items, [w.lower() for w in args.words])
        print(f"{len(hits)} of {len(items)} match" + (", the best 12:" if len(hits) > 12 else ":" if hits else "."))
        for i in hits[:12]:
            print(f"\n{i['name']} ({i['kind']}, {i['source']}; {SECTIONS[i['section']].split(':')[0].lower()})\n"
                  f"  {i['description'][:300]}\n  {i['path']}")
        return 0
    for section, title in SECTIONS.items():
        part = [i for i in items if i["section"] == section]
        print(f"\n## {title} ({len(part)})")
        for kind in ("skill", "command", "agent"):
            for source in dict.fromkeys(i["source"] for i in part if i["kind"] == kind):
                names = [i["name"] for i in part if i["kind"] == kind and i["source"] == source]
                print(f"{source} {kind}s ({len(names)}): {', '.join(names)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
