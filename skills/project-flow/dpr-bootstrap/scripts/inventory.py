#!/usr/bin/env python3
"""Read-only inventory of a project folder for /dpr-bootstrap. Prints a compact report; changes nothing.

Usage: bash py.sh inventory.py [--path <project folder>] [--tools node,npm,dotnet,python,docker,gh,openspec,...]
"""
import argparse, os, shutil, subprocess, sys

TOOLS = "git,gh,node,npm,pnpm,python,uv,dotnet,go,cargo,java,docker,openspec"
KEYS = """
CLAUDE.md README.md LICENSE .gitignore .gitattributes .editorconfig .ignore .env.example
docs/discovery.md docs/idea.md docs/roadmap.md docs/adr openspec openspec/config.yaml .claude/settings.json
.github/workflows .github/pull_request_template.md docker-compose.yml compose.yaml Makefile justfile
package.json pyproject.toml global.json go.mod Cargo.toml pom.xml .pre-commit-config.yaml .husky
""".split()
NAMES = {"python": ["python", "python3"]}  # one tool under several names: the first that works
VERSION = {"go": ["version"]}              # everything else answers --version


def run(*command):
    """(exit code, lines of stdout, lines of stderr); the code is None if the command cannot be run."""
    path = shutil.which(command[0])  # finds npm.cmd and the like on Windows
    if not path:
        return None, [], []
    try:
        res = subprocess.run([path, *command[1:]], stdin=subprocess.DEVNULL, capture_output=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        return None, [], []
    out, err = ([l.strip() for l in s.decode("utf-8", "replace").splitlines() if l.strip()]
                for s in (res.stdout, res.stderr))
    return res.returncode, out, err


def folder():
    print("## Folder")
    print("path:", os.getcwd())
    entries = sorted((e for e in os.scandir(".") if e.name != ".git"), key=lambda e: (not e.is_dir(), e.name.lower()))
    print("top-level entries:", len(entries))
    print(", ".join(e.name + "/" * e.is_dir() for e in entries[:40]))


def repository():
    print("\n## Git")
    if not os.path.exists(".git"):
        print("repository: no")
        return
    print("repository: yes")
    print("branch:", "".join(run("git", "branch", "--show-current")[1]))
    print("commits:", "".join(run("git", "rev-list", "--count", "HEAD")[1]) or 0)
    print("remotes:", "; ".join(run("git", "remote", "-v")[1]))
    print("uncommitted paths:", len(run("git", "status", "--porcelain")[1]))


def key_files():
    print("\n## Key files (present = yes)")
    for key in KEYS:
        if os.path.exists(key):
            print("yes ", key)
    print("(absent: everything not listed above)")
    projects = []
    for here, folders, files in os.walk("."):
        depth = 0 if here == "." else here.count(os.sep)
        folders[:] = sorted(f for f in folders if f not in (".git", "node_modules")) if depth < 2 else []
        projects += [f for f in sorted(files) if f.endswith((".sln", ".slnx", ".csproj"))]
    if projects:
        print("dotnet projects:", ", ".join(projects[:5]))


def tools(names):
    print("\n## Tools (first line of the version)")
    for tool in names:
        answer = "MISSING"
        for name in NAMES.get(tool, [tool]):
            code, out, err = run(name, *VERSION.get(tool, ["--version"]))
            if code == 0:
                answer = (out + err + [""])[0] + (f" (as {name})" if name != tool else "")
                break
            if shutil.which(name) and answer == "MISSING":
                answer = f"found as {name}, but does not run"
        print(f"{tool:<9} {answer}")
    if shutil.which("docker"):
        code, out, _ = run("docker", "info", "--format", "{{.ServerVersion}}")
        print(f"docker daemon: running ({out[0]})" if code == 0 and out else "docker daemon: NOT running")
    if shutil.which("gh"):
        _, out, err = run("gh", "auth", "status")
        for line in (out + err)[:2]:
            print("gh:", line)


def main():
    parser = argparse.ArgumentParser(description="Read-only inventory of a project folder.")
    parser.add_argument("--path", default=".")
    parser.add_argument("--tools", default=TOOLS, help="comma-separated")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    os.chdir(args.path)
    folder()
    repository()
    key_files()
    tools([t.strip() for t in args.tools.split(",") if t.strip()])


if __name__ == "__main__":
    main()
