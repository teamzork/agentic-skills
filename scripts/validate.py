"""Check the catalog, skill packages and optionally a Skills CLI installation."""
import argparse
from pathlib import Path
import re
import subprocess

import yaml

ROOT = Path(__file__).resolve().parents[1]
# Keep paths recorded by existing installations. New skills use the same name in both places.
LEGACY = {
    "zork-class-naming": "artis-class-naming",
    "zork-mobile-responsiveness": "mobile-responsiveness",
    "zork-search-commands": "artis-search-commands",
    "zork-ui-review": "artis-ui-review",
}
VERSION = r"(?:0|[1-9]\d*)(?:\.(?:0|[1-9]\d*)){2}"
RESOURCE = r"(?<![\w/-])(?:\./)?(?:assets|references|scripts)/[\w./-]*[\w-]\.[\w-]+"
FIELDS = {"name", "description", "metadata", "license", "allowed-tools", "compatibility"}


def check(ok, message):
    if not ok:
        raise ValueError(message)


def validate(path, installed):
    source = path.read_text()
    header = re.match(r"\A---\n(.*?)\n---\n", source, re.S)
    check(header and source[header.end():].strip(), "missing frontmatter or instructions")
    data = yaml.safe_load(header[1])
    check(isinstance(data, dict), "expected a YAML mapping")
    check(not (data.keys() - FIELDS), f"unknown fields: {data.keys() - FIELDS}")
    folder = path.parent
    name = data.get("name", "")
    check(name == LEGACY.get(folder.name, folder.name), "name and directory disagree")
    check(len(name) <= 64 and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name), "invalid name")
    desc = data.get("description")
    check(isinstance(desc, str) and 0 < len(desc.strip()) <= 1024
          and not re.search("[<>]", desc), "invalid description")
    meta = data.get("metadata")
    check(isinstance(meta, dict) and meta.get("author")
          and all(isinstance(v, str) and v.strip() for v in meta.values()), "invalid metadata")
    check(re.fullmatch(VERSION, meta.get("version", "")), "expected a quoted X.Y.Z version")
    check(isinstance(data.get("allowed-tools", ""), str), "allowed-tools must be a string")
    check(data.get("license") == "MIT" and
          (folder / "LICENSE").read_bytes() == (ROOT / "LICENSE").read_bytes(), "license mismatch")
    for ref in set(re.findall(RESOURCE, source)):
        target = (folder / ref).resolve()
        check(target.is_relative_to(folder) and target.is_file(), f"missing or external file: {ref}")
    for file in folder.rglob("*"):
        check(not file.is_symlink(), f"symlink in skill: {file.name}")
        if not file.is_file() or file.name == ".DS_Store":
            continue
        if file.suffix in (".yaml", ".yml"):
            yaml.safe_load(file.read_text())
        if file.suffix == ".sh":
            check(file.stat().st_mode & 0o111, f"{file.name} must be executable")
            subprocess.run(["bash", "-n", str(file)], check=True)
        if file.suffix in (".md", ".yaml", ".yml", ".sh", ".py"):
            check(not re.search(r"/(?:Users|home)/[\w.-]+/", file.read_text()),
                  f"local home path in {file.name}")
        if installed:
            copy = installed / name / file.relative_to(folder)
            check(copy.read_bytes() == file.read_bytes(), f"installation differs: {file.name}")
    return name


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--installed", type=Path, help="isolated .agents/skills directory")
    args = parser.parse_args()
    catalog = re.findall(r"\[([\w-]+)\]\(([\w-]+)/SKILL\.md\)", (ROOT / "README.md").read_text())
    found = []
    for path in sorted(ROOT.glob("*/SKILL.md")):
        try:
            found.append((validate(path, args.installed), path.parent.name))
        except (OSError, ValueError, yaml.YAMLError, subprocess.CalledProcessError) as error:
            raise SystemExit(f"{path.relative_to(ROOT)}: {error}") from error
    check(found and len(dict(found)) == len(found), "missing or duplicate skills")
    check(sorted(found) == sorted(catalog), "README catalog and skill names/paths disagree")
    if args.installed:
        check({d.name for d in args.installed.iterdir() if d.is_dir()} == set(dict(found)),
              "installed skill names differ from the catalog")
    print(f"Validated {len(found)} skills" + (" and installed files" if args.installed else ""))


if __name__ == "__main__":
    main()
