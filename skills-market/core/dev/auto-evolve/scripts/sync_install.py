"""Check or install a reviewed one-skill Git change. Never access the network."""

import argparse
import os
import re
import stat
import subprocess
import tempfile
from pathlib import Path, PurePosixPath
from typing import Optional

import yaml

REGISTRY = "registry/skills.yaml"


def require(condition: object, message: str) -> None:
    if not condition:
        raise ValueError(message)


def git(*args: str) -> bytes:
    return subprocess.check_output(["git", *args])


def release(ref: str, skill: str) -> tuple:
    require(re.fullmatch(r"[0-9a-f]{40}", ref), "Use full Git commit or tree IDs")
    registry = yaml.safe_load(git("show", f"{ref}:{REGISTRY}"))
    entry = registry["skills"][skill]
    require(entry["id"] == skill and entry["status"] == "active", "Inactive or mismatched ID")
    root = entry["canonical_path"]
    require(re.fullmatch(r"skills-market/[A-Za-z0-9_./-]+", root)
            and ".." not in root.split("/"), "Unexpected skill path")
    files = {}
    for record in git("ls-tree", "-r", "-z", ref, "--", root + "/").split(b"\0"):
        if not record:
            continue
        meta, path = record.decode().split("\t", 1)
        mode, _, oid = meta.split()
        rel = PurePosixPath(path).relative_to(root).as_posix()
        files[rel] = (mode, oid)
    doc = git("cat-file", "blob", files["SKILL.md"][1]).decode()
    header = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)", doc, re.S)
    require(header, "Missing skill frontmatter")
    front = yaml.safe_load(header.group(1))
    version = entry.pop("version")
    require(version == front["metadata"]["version"], "Version mismatch")
    require(re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version), "Invalid version")
    return registry, root, files, front["name"], version


def read_local(root: Path, rel: str) -> Optional[bytes]:
    path = root
    for component in PurePosixPath(rel).parts:
        require(component.lower() not in ("..", ".git") and "\\" not in component
                and ":" not in component,
                f"Unexpected path: {rel}")
        path = path / component
        require(not path.is_symlink(), f"Linked path: {rel}")
    if not path.exists():
        return None
    require(path.is_file(), f"Expected regular file: {rel}")
    return path.read_bytes()


def plan(base: str, target: str, skill: str, leaf: Path) -> list:
    old_registry, root, old, old_name, start = release(base, skill)
    registry, dest, new, name, end = release(target, skill)
    require(root == dest and old_name == name and registry == old_registry,
            "Expected only this skill's version to change in the registry")
    major, minor, patch = map(int, start.split("."))
    require(end in {f"{major}.{minor}.{patch + 1}", f"{major}.{minor + 1}.0"},
            "Expected one PATCH or MINOR release")
    paths = git("diff", "--no-renames", "--name-only", "-z", base, target).decode()
    require(all(p == REGISTRY or p.startswith(root + "/") for p in paths.split("\0") if p),
            "Diff contains unrelated paths")
    require(leaf.is_dir() and not leaf.is_symlink(), "Use an existing unlinked installation")
    require(leaf.name in {skill, name, PurePosixPath(root).name}
            and ".system" not in leaf.resolve().parts
            and leaf.resolve() != Path(root).resolve(), "Wrong installation directory")
    require(old.keys() <= new.keys(), "Review deletions or renames manually")
    changes = []
    for rel in sorted(new, key=lambda key: (key == "SKILL.md", key)):
        if old.get(rel) == new[rel]:
            continue
        mode, oid = new[rel]
        require(mode in {"100644", "100755"}, f"Unsupported Git mode: {rel}")
        if rel in old:
            require(old[rel][0] == mode, f"Review mode change: {rel}")
        before = git("cat-file", "blob", old[rel][1]) if rel in old else None
        after = git("cat-file", "blob", oid)
        current = read_local(leaf, rel)
        if current == after:
            continue
        require(current == before, f"Local edits or missing file: {rel}")
        changes.append((rel, before, after, int(mode[-3:], 8)))
    print(f"{skill} {start} -> {end}: {len(changes)} file(s) pending")
    return changes


def install(leaf: Path, rel: str, before: Optional[bytes], after: bytes, mode: int) -> None:
    path = leaf / rel
    require(read_local(leaf, rel) == before, f"Changed during sync: {rel}")
    path.parent.mkdir(parents=True, exist_ok=True)
    if before is not None:
        mode = stat.S_IMODE(path.stat().st_mode) & 0o777
    temp = tempfile.NamedTemporaryFile(dir=path.parent, delete=False)
    try:
        with temp:
            temp.write(after)
        os.chmod(temp.name, mode)
        require(read_local(leaf, rel) == before, f"Changed during sync: {rel}")
        os.replace(temp.name, path)
    finally:
        Path(temp.name).unlink(missing_ok=True)
    require(read_local(leaf, rel) == after, f"Could not verify {rel}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skill", required=True, help="Stable collection ID")
    parser.add_argument("--installed", required=True, type=Path, help="Installed skill folder")
    parser.add_argument("--base", required=True, help="Original commit or tree SHA")
    parser.add_argument("--target", required=True, help="Reviewed commit or tree SHA")
    parser.add_argument("--apply", action="store_true", help="Write the verified release locally")
    args = parser.parse_args()
    try:
        require(not git("rev-parse", "--show-prefix").strip(), "Run at collection root")
        changes = plan(args.base, args.target, args.skill, args.installed)
        for rel, before, after, mode in changes:
            print(("Installing" if args.apply else "Would install"), rel)
            if args.apply:
                install(args.installed, rel, before, after, mode)
        if args.apply:
            require(not plan(args.base, args.target, args.skill, args.installed),
                    "Installation incomplete")
    except (KeyError, IndexError, TypeError, OSError, ValueError, yaml.YAMLError,
            subprocess.CalledProcessError) as error:
        parser.exit(1, f"Cannot sync: {error}\n")


if __name__ == "__main__":
    main()
