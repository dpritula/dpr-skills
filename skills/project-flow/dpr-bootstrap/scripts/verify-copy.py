#!/usr/bin/env python3
"""Fresh-copy check for /dpr-bootstrap: copies the files git would commit (tracked + untracked, not ignored)
into an empty temp folder and runs the project's one check command there, so a result never depends on
local leftovers (node_modules, .venv, caches, uncommitted-but-ignored files). Needs no commit.

The commands run in PowerShell on Windows and in sh elsewhere.
Usage: bash py.sh verify-copy.py --command "<one check command>" [--setup "<install/restore command>"] [--keep]
Prints the temp path, the exit code of each step and the tail of the output. Exit code = the check's exit code.
"""
import argparse, os, shutil, stat, subprocess, sys, tempfile

WINDOWS = os.name == "nt"


def copy_files(target):
    """Copies what git would commit from the current folder; returns the number of files."""
    res = subprocess.run(["git", "ls-files", "-co", "--exclude-standard", "-z"], stdout=subprocess.PIPE)
    if res.returncode:
        sys.exit("verify-copy: git could not list the files")
    count = 0
    for name in dict.fromkeys(os.fsdecode(n) for n in res.stdout.split(b"\0") if n):
        if os.path.isfile(name) or os.path.islink(name):  # not: deleted but still tracked, submodules
            dest = os.path.join(target, name)
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            shutil.copy2(name, dest, follow_symlinks=False)
            count += 1
    return count


def decode(data):
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return data.decode("oem" if WINDOWS else "utf-8", "replace")


def run_step(command, folder, tail):
    print(f"\n>> {command}", flush=True)
    shell = ["powershell", "-NoProfile", "-Command"] if WINDOWS else ["sh", "-c"]
    # Into a file, not a pipe: a build server that outlives the command would keep a pipe open forever.
    with tempfile.TemporaryFile() as log:
        code = subprocess.run(shell + [command], cwd=folder, stdin=subprocess.DEVNULL,
                              stdout=log, stderr=subprocess.STDOUT).returncode
        log.seek(0)
        lines = decode(log.read()).splitlines()
    for line in lines[-tail:] if tail else []:
        print(line)
    print("exit:", code)
    return code


def remove(folder):
    def writable(func, path, _):  # Windows refuses to delete read-only files
        try:
            os.chmod(path, stat.S_IWRITE)
            func(path)
        except OSError:
            pass
    shutil.rmtree(folder, onerror=writable)
    if os.path.exists(folder):
        print("not fully removed, still in use:", folder)


def main():
    parser = argparse.ArgumentParser(description="Runs the check command in a fresh copy of the project.")
    parser.add_argument("--command", required=True)
    parser.add_argument("--setup", default="")
    parser.add_argument("--path", default=".")
    parser.add_argument("--tail", type=int, default=40, help="lines of output to print per step")
    parser.add_argument("--keep", action="store_true", help="do not delete the copy")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    os.chdir(args.path)
    folder = tempfile.mkdtemp(prefix="dpr-verify-")
    code = 1
    try:
        print(f"copy: {folder} ({copy_files(folder)} files)")
        for step in filter(None, (args.setup, args.command)):
            code = run_step(step, folder, args.tail)
            if code:
                break
    finally:
        if not args.keep:
            remove(folder)
    return code


if __name__ == "__main__":
    sys.exit(main())
