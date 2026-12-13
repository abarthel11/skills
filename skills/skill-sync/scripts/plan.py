#!/usr/bin/env python3
"""Read-only comparison of complete, pinned Git skill inventories."""
import argparse
import hashlib
import json
import re
import sys

NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
BLOB = re.compile(r"[0-9a-f]{40}\Z")
DIGEST = re.compile(r"[0-9a-f]{64}\Z")


def fail(message):
    raise ValueError(message)


def check_name(name):
    if not isinstance(name, str) or len(name) > 64 or not NAME.fullmatch(name):
        fail(f"Invalid skill name: {name!r}")
    return name


def digest(entries):
    if not isinstance(entries, list):
        fail("Skill inventory must be an array of file entries")
    paths = set()
    normalized = []
    for entry in entries:
        if not isinstance(entry, dict):
            fail("Invalid file entry")
        path, sha, mode = (entry.get(key) for key in ("path", "sha", "mode"))
        if (not isinstance(path, str) or not path or "\\" in path
                or any(ord(char) < 32 for char in path)
                or any(part in ("", ".", "..", ".git") for part in path.split("/"))):
            fail(f"Unsafe relative path: {path!r}")
        if path in paths:
            fail(f"Duplicate path: {path}")
        if not isinstance(sha, str) or not BLOB.fullmatch(sha):
            fail(f"Invalid Git blob SHA for {path}")
        if mode not in ("100644", "100755"):
            fail(f"Unsupported file mode for {path}: {mode!r}")
        paths.add(path)
        normalized.append([path, mode, sha])
    if "SKILL.md" not in paths:
        fail("Missing root SKILL.md")
    for path in paths:
        parts = path.split("/")
        if any("/".join(parts[:i]) in paths for i in range(1, len(parts))):
            fail(f"File/directory collision: {path}")
    encoded = json.dumps(sorted(normalized), ensure_ascii=True, separators=(",", ":")).encode()
    return hashlib.sha256(encoded).hexdigest()


def inventory(value):
    if not isinstance(value, dict):
        fail("Inventories must be objects")
    return {check_name(name): digest(entries) for name, entries in value.items()}


def baseline(value):
    if value is None:
        return {}
    if not isinstance(value, dict) or type(value.get("version")) is not int or value["version"] != 1:
        fail("Unsupported baseline version")
    skills = value.get("skills")
    if not isinstance(skills, dict):
        fail("Invalid baseline skills")
    for name, pair in skills.items():
        check_name(name)
        if not isinstance(pair, dict) or set(pair) != {"local", "remote"}:
            fail(f"Invalid baseline entry for {name}")
        if any(not isinstance(d, str) or not DIGEST.fullmatch(d) for d in pair.values()):
            fail(f"Invalid baseline digest for {name}")
    return skills


def classify(local, remote, previous):
    if local is None and remote is None:
        return ("missing_both" if previous else "not_found", None)
    if local is None:
        return ("missing_local", None) if previous else ("remote_only", "pull")
    if remote is None:
        return ("missing_remote", None) if previous else ("local_only", "push")
    if local == remote:
        return "in_sync", None
    if previous is None:
        return "conflict_no_baseline", None
    lc, rc = local != previous["local"], remote != previous["remote"]
    if lc and rc:
        return "conflict_both_changed", None
    if lc:
        return "local_changed", "push"
    if rc:
        return "remote_changed", "pull"
    return "in_sync_known_difference", None


def plan(data):
    if not isinstance(data, dict):
        fail("Input must be an object")
    local, remote = inventory(data.get("local")), inventory(data.get("remote"))
    previous = baseline(data.get("baseline"))
    operation = data.get("operation", "status")
    if operation not in ("status", "pull", "push", "sync"):
        fail("Invalid operation")
    names = data.get("names")
    if names is not None:
        if not isinstance(names, list) or not names:
            fail("names must be a nonempty array when provided")
        names = {check_name(name) for name in names}
    else:
        names = set(local) | set(remote) | set(previous)
    rows = []
    for name in sorted(names):
        left, right = local.get(name), remote.get(name)
        status, direction = classify(left, right, previous.get(name))
        rows.append({
            "name": name,
            "local": left,
            "remote": right,
            "status": status,
            "proposed_action": direction,
            "in_requested_direction": direction is not None and operation in (direction, "sync"),
        })
    return {"operation": operation, "skills": rows, "writes_performed": False}


def no_duplicates(pairs):
    value = {}
    for key, item in pairs:
        if key in value:
            fail(f"Duplicate JSON key: {key}")
        value[key] = item
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory", help="JSON input file, or - for standard input")
    args = parser.parse_args()
    try:
        if args.inventory == "-":
            data = json.load(sys.stdin, object_pairs_hook=no_duplicates)
        else:
            with open(args.inventory, encoding="utf-8") as source:
                data = json.load(source, object_pairs_hook=no_duplicates)
        print(json.dumps(plan(data), indent=2, sort_keys=True))
    except (OSError, ValueError) as error:
        parser.exit(2, f"Invalid sync inventory: {error}\n")


if __name__ == "__main__":
    main()
