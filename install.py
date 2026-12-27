#!/usr/bin/env python3
"""Links the skills, the subagents and the shared rules into ~/.claude, so Claude Code loads them.

The links point to a separate copy of this repository, ~/.claude/dpr/repo, which always holds
the published `develop`. So a branch or a half-done edit in a working folder never reaches a
running session. Run it again after a merge into `develop`: it updates the copy.

Skills are grouped in folders (skills/<group>/<skill>/SKILL.md); Claude Code's skills folder is
flat, so each skill is linked by its own folder name, which must be unique across groups.
Windows gets directory junctions (no admin rights needed), macOS and Linux get symlinks.
Safe to re-run: only links are replaced, real folders are left alone with a warning.

Usage: python install.py          (python3 on macOS and Linux) link to the copy, updated first
       python install.py --here   link to this folder, to try a branch before it is merged
Exit code: 0 done, 1 stopped or done in part.
"""
import argparse, os, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CLAUDE = Path.home() / ".claude"
COPY = CLAUDE / "dpr" / "repo"
BRANCH = "develop"


def git(folder, *args):
    """Output of a git command; None if it failed. Its error message goes to the terminal."""
    res = subprocess.run(["git", "-C", str(folder), *args], stdout=subprocess.PIPE)
    return res.stdout.decode("utf-8", "replace").strip() if res.returncode == 0 else None


def update_copy():
    """Clones or updates the copy. Returns False if it could not be updated but is usable."""
    if not os.path.lexists(COPY):
        url = git(ROOT, "remote", "get-url", "origin")
        if not url:
            sys.exit("This folder has no git remote `origin` to copy from. To link to it directly: install.py --here")
        COPY.parent.mkdir(parents=True, exist_ok=True)
        if git(COPY.parent, "clone", "--quiet", "--branch", BRANCH, url, str(COPY)) is None:
            sys.exit("The copy could not be cloned; the links are unchanged.")
        return True
    if not (COPY / ".git").exists():
        sys.exit(f"{COPY} is not a git repository: move it away and run this again. The links are unchanged.")
    if git(COPY, "status", "--porcelain") != "" or git(COPY, "branch", "--show-current") != BRANCH:
        sys.exit(f"{COPY} has edits of its own or is not on {BRANCH}. Nobody should work there: "
                 "save what you need, clean it and run this again. The links are unchanged.")
    if git(COPY, "fetch", "--quiet", "origin", BRANCH) is None:
        print("warning: no update (offline?), the copy stays as it is", file=sys.stderr)
        return False
    git(COPY, "merge", "--quiet", "--ff-only", "FETCH_HEAD")
    if git(COPY, "rev-parse", "HEAD") != git(COPY, "rev-parse", "FETCH_HEAD"):
        sys.exit(f"{COPY} has commits that are not in the published {BRANCH}: "
                 "move the folder away and run this again. The links are unchanged.")
    return True


def find_links(source):
    """Every link to make, as {link: target}."""
    links = {}
    for file in sorted((source / "skills").rglob("SKILL.md")):
        link = CLAUDE / "skills" / file.parent.name
        if link in links:
            sys.exit(f"Two skills named '{file.parent.name}': {links[link]} and {file.parent}. Names must be unique.")
        links[link] = file.parent
    if not links:
        sys.exit(f"No skills in {source}; the links are unchanged.")
    links[CLAUDE / "dpr" / "shared"] = source / "shared"
    links[CLAUDE / "agents" / "dpr"] = source / "agents"  # Claude Code scans agents/ recursively
    return links


def link_target(path):
    """Where a symlink or a junction points; None for anything else."""
    try:
        target = os.readlink(path)
    except OSError:
        return None
    return target[4:] if target.startswith("\\\\?\\") else target


def make_link(link, target):
    """Returns False if a real file or folder is in the way."""
    old = link_target(link)
    if old is not None and os.path.normcase(os.path.normpath(old)) == os.path.normcase(str(target)):
        print(f"kept   {link} -> {target}")
        return True
    if old is not None:
        os.unlink(link)  # the link only, never what it points to
    elif os.path.lexists(link):
        print(f"warning: {link} is not a link: move it away and run this again", file=sys.stderr)
        return False
    link.parent.mkdir(parents=True, exist_ok=True)
    if os.name == "nt":
        import _winapi
        _winapi.CreateJunction(str(target), str(link))
    else:
        os.symlink(target, link, target_is_directory=True)
    print(f"linked {link} -> {target}")
    return True


def main():
    parser = argparse.ArgumentParser(description="Links the skills into ~/.claude.")
    parser.add_argument("--here", action="store_true", help="link to this folder instead of the copy of develop")
    args = parser.parse_args()
    # Not line-buffered: a reader that closes the pipe early must not stop the work halfway.
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")

    complete = True if args.here else update_copy()
    source = ROOT if args.here else COPY
    for link, target in find_links(source).items():
        complete = make_link(link, target) and complete
    print(f"source: {source}, {git(source, 'log', '-1', '--format=%h %s') or 'no git history'}")
    if args.here:
        print("Edits in this folder now reach every session at once. To go back to the copy: install.py")
    profile = CLAUDE / "dpr" / "profile.md"
    if not profile.exists():
        print(f"No profile yet: copy profile.example.md to {profile} and adjust it (optional).")
    return 0 if complete else 1


if __name__ == "__main__":
    sys.exit(main())
