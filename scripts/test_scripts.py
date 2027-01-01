#!/usr/bin/env python3
"""Tests of install.py and of the scripts the skills run. Everything happens in temp folders:
a home folder of its own and a local `origin`, so the real ~/.claude and the network are not touched.

Usage: bash shared/scripts/py.sh scripts/test_scripts.py [-v]
"""
import importlib.util, json, os, re, shutil, stat, subprocess, sys, tempfile, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHARED = ROOT / "shared" / "scripts"
EXPLAIN = ROOT / "skills" / "project-flow" / "dpr-explain" / "scripts"
BOOTSTRAP = ROOT / "skills" / "project-flow" / "dpr-bootstrap" / "scripts"
PROTOTYPE = ROOT / "skills" / "project-flow" / "dpr-prototype" / "scripts"
WINDOWS = os.name == "nt"


def find_bash():
    """Git Bash on Windows: a plain `bash` there may be the one of WSL."""
    if not WINDOWS:
        return "bash"
    core = subprocess.run(["git", "--exec-path"], capture_output=True, text=True, check=True).stdout.strip()
    return str(Path(core).parents[2] / "bin" / "bash.exe")


BASH = find_bash()


def run(*command, cwd=None, text="", **env):
    res = subprocess.run([str(c) for c in command], cwd=cwd, env={**os.environ, **env},
                         input=text.encode("utf-8"), stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return res.returncode, res.stdout.decode("utf-8", "replace").replace("\r\n", "\n")


def git(folder, *args):
    code, out = run("git", "-C", folder, "-c", "user.name=test", "-c", "user.email=test@example.com", *args)
    assert code == 0, out
    return out


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))


class TempCase(unittest.TestCase):
    def setUp(self):
        # Resolved: the temp folder is a symlink on macOS and may be a short name on Windows.
        self.tmp = Path(os.path.realpath(tempfile.mkdtemp(prefix="dpr-test-")))
        self.addCleanup(shutil.rmtree, self.tmp, onerror=lambda f, p, _: (os.chmod(p, stat.S_IWRITE), f(p)))


class Install(TempCase):
    def setUp(self):
        super().setUp()
        self.work, self.home = self.tmp / "work", self.tmp / "home"
        self.claude = self.home / ".claude"
        self.copy = self.claude / "dpr" / "repo"
        self.home.mkdir()
        write(self.work / "skills/flow/one/SKILL.md", "one")
        write(self.work / "skills/flow/two/SKILL.md", "two")
        write(self.work / "shared/rule.md", "rule")
        write(self.work / "agents/worker.md", "worker")
        shutil.copy(ROOT / "install.py", self.work)
        git(self.work, "init", "-q")
        git(self.work, "checkout", "-q", "-b", "develop")
        git(self.work, "add", "-A")
        git(self.work, "commit", "-qm", "first")
        git(self.tmp, "clone", "-q", "--bare", "work", "origin.git")
        git(self.work, "remote", "add", "origin", str(self.tmp / "origin.git"))

    def install(self, *args, code=0):
        got, out = run(sys.executable, self.work / "install.py", *args, HOME=str(self.home), USERPROFILE=str(self.home))
        self.assertEqual(got, code, out)
        return out

    def skill(self, name="one"):
        return (self.claude / "skills" / name / "SKILL.md").read_text()

    def test_install_and_repeat(self):
        self.assertEqual(self.install().count("linked"), 4)
        self.assertEqual(self.skill(), "one")
        self.assertEqual((self.claude / "dpr/shared/rule.md").read_text(), "rule")
        self.assertEqual((self.claude / "agents/dpr/worker.md").read_text(), "worker")
        out = self.install()
        self.assertEqual((out.count("kept"), out.count("linked")), (4, 0))
        self.assertEqual(self.skill(), "one")

    def test_work_in_progress_stays_out_until_published(self):
        self.install()
        git(self.work, "checkout", "-q", "-b", "feat/x")
        write(self.work / "skills/flow/one/SKILL.md", "draft")
        self.install()
        self.assertEqual(self.skill(), "one")
        git(self.work, "commit", "-qam", "second")
        git(self.work, "push", "-q", "origin", "feat/x:develop")
        self.install()
        self.assertEqual(self.skill(), "draft")

    def test_here_and_back(self):
        self.install("--here")
        self.assertFalse(self.copy.exists())
        write(self.work / "skills/flow/one/SKILL.md", "draft")
        self.assertEqual(self.skill(), "draft")
        self.install()
        self.assertEqual(self.skill(), "one")
        self.assertEqual((self.work / "skills/flow/one/SKILL.md").read_text(), "draft")

    def test_real_folder_is_left_alone(self):
        write(self.claude / "skills/one/SKILL.md", "mine")
        write(self.claude / "skills/other/SKILL.md", "other")
        self.assertIn("is not a link", self.install(code=1))
        self.assertEqual((self.skill(), self.skill("two"), self.skill("other")), ("mine", "two", "other"))

    def test_edits_in_the_copy_are_not_lost(self):
        self.install()
        write(self.copy / "shared/rule.md", "edited")
        self.assertIn("edits of its own", self.install(code=1))
        self.assertEqual((self.copy / "shared/rule.md").read_text(), "edited")

    def test_commits_in_the_copy_are_not_lost(self):
        self.install()
        write(self.copy / "shared/rule.md", "edited")
        git(self.copy, "commit", "-qam", "local")
        self.assertIn("commits that are not", self.install(code=1))
        self.assertEqual((self.copy / "shared/rule.md").read_text(), "edited")

    def test_offline_keeps_the_old_copy(self):
        self.install()
        (self.tmp / "origin.git").rename(self.tmp / "gone.git")
        self.assertIn("no update", self.install(code=1))
        self.assertEqual(self.skill(), "one")

    def test_same_name_twice(self):
        write(self.work / "skills/other/one/SKILL.md", "again")
        self.assertIn("Two skills named 'one'", self.install("--here", code=1))
        self.assertFalse((self.claude / "skills").exists())


class PySh(TempCase):
    def py_sh(self, **commands):
        """Runs py.sh with these commands first on PATH."""
        for name, body in commands.items():
            write(self.tmp / name, f"#!/bin/sh\n{body}\n")
            os.chmod(self.tmp / name, 0o755)
        write(self.tmp / "hello.py", "import sys; print('hello', sys.argv[1:]); sys.exit(5)")
        return run(BASH, SHARED / "py.sh", self.tmp / "hello.py", "a b", PATH=f"{self.tmp}{os.pathsep}{os.environ['PATH']}")

    def test_finds_python(self):
        self.assertEqual(self.py_sh(), (5, "hello ['a b']\n"))

    def test_skips_the_store_stub(self):
        real = Path(sys.executable).as_posix()
        self.assertEqual(self.py_sh(python3="echo Python was not found; exit 49", python=f'exec "{real}" "$@"'),
                         (5, "hello ['a b']\n"))

    def test_no_python(self):
        code, out = self.py_sh(python3="exit 49", python="exit 49", py="exit 1")
        self.assertEqual(code, 127)
        self.assertIn("no working Python", out)


class Checks(TempCase):
    def test_context(self):
        write(self.tmp / "docs/ttt.md", "text with the anchor here\n")
        write(self.tmp / "brief.md", "# Brief\n- not a pointer\n\n## Context\n\n"
              "- `docs/ttt.md` → `the anchor`: why\n- `docs/ttt.md` → `other`\n- `docs/no.md` → `x`\n- no backticks\n\n"
              "## Next\n- not a pointer\n")
        self.assertEqual(run(BASH, SHARED / "check_context.sh", "brief.md", cwd=self.tmp),
                         (0, "malformed: - no backticks\nanchor not found: docs/ttt.md → other\nmissing: docs/no.md\n"))

    def test_context_quotes(self):
        write(self.tmp / "a.ts", "export function save(\r\n  id: string,\r\n  patch: Patch\r\n): Plan {\r\n  throw new NotFound(id)\r\n")
        line = "- `a.ts` → `export function save(` — "
        write(self.tmp / "brief.md", "## Context\n" + "\n".join(line + end for end in (
            "as is: `save(id: string, patch: Patch): Plan`, throws `NotFound`", "as is: `save(id: number`, throws `NotFound`",
            "as is: saves the plan", "edit: add `dryRun`")) + "\n")
        self.assertEqual(run(BASH, SHARED / "check_context.sh", "brief.md", cwd=self.tmp),
                         (0, "not in the file: a.ts → save(id: number\nnothing quoted: a.ts → export function save(\n"))

    def test_scenarios(self):
        change = self.tmp / "openspec/changes/x"
        write(change / "specs/a/spec.md", "#### Scenario: Covered\r\n#### Scenario: Left out \r\n")
        write(change / "tasks.md", '## 1. One\n> Model: sonnet\n- [ ] 1.1 test "Covered"\n## 2. Two\n')
        write(self.tmp / "src/a.test.js", "it('Covered')")
        git(self.tmp, "init", "-q")
        self.assertEqual(run(BASH, SHARED / "check_scenarios.sh", "x", "tasks", cwd=self.tmp),
                         (0, "uncovered: Left out\nno model line: ## 2. Two\n"))
        self.assertEqual(run(BASH, SHARED / "check_scenarios.sh", "x", "tests", cwd=self.tmp),
                         (0, "no test: Left out\n"))

    def test_scenarios_unchanged_need_no_task(self):
        main = "### Requirement: R\n#### Scenario: Same\n- **WHEN** a\n\n#### Scenario: Other\n- **WHEN** b\n"
        write(self.tmp / "openspec/specs/a/spec.md", main)
        change = self.tmp / "openspec/changes/x"
        write(change / "specs/a/spec.md", "## MODIFIED Requirements\r\n" + main.replace("WHEN** b", "WHEN** c").replace("\n", "\r\n")
              + "#### Scenario: New\r\n- **WHEN** a\r\n")
        write(change / "specs/b/spec.md", "#### Scenario: Same\n- **WHEN** a\n")  # another capability
        write(change / "tasks.md", '- [ ] 1.1 test "New"\n')
        code, out = run(BASH, SHARED / "check_scenarios.sh", "x", "tasks", cwd=self.tmp)
        self.assertEqual((code, sorted(out.splitlines())), (0, ["uncovered: Other", "uncovered: Same"]))

    def test_scenarios_only_in_titles(self):
        """A name counts in a test title only: not in a comment, a body, another string or a todo test."""
        cases = {
            "a.test.ts": ("// Ts comment\n/* it('Ts block') */\n// it('Ts disabled')\nit(\n  'Ts wrapped: it works', () => {\n"
                          "  expect(x).toBe('Ts body'); /re/.test('Ts regex') })\nit.todo('Ts todo')\n"
                          "it.each([[1, f(2)]])('Ts each %s', () => {})\ntest.only(`Ts tick`, () => {})\nit('Ts isn\\'t', f)\n"
                          "const s = \"it('Ts nested')\"\n",
                          ["Ts wrapped", "Ts each", "Ts tick", "Ts isn't"],
                          ["Ts comment", "Ts block", "Ts disabled", "Ts body", "Ts regex", "Ts todo", "Ts nested"]),
            "test_a.py": ("# Py comment\n# def test_py_disabled(): pass\ndef test_py_title_503():\n    \"\"\"Py docstring\"\"\"\n"
                          "def py_helper(): pass\n",
                          ["Py title (503)"], ["Py comment", "Py disabled", "Py docstring", "Py helper"]),
            "a_test.go": ("// Go comment\nfunc TestGoFunction(t *testing.T) {\n t.Run(\"Go run\", f)\n cmd.Run(\"Go command\")\n}\n",
                          ["Go function", "Go run"], ["Go comment", "Go command"]),
            "OrderTests.cs": ('[Fact(DisplayName = "Cs display")]\npublic void A() {}\n[Fact]\npublic async Task Cs_marked() {}\n'
                              "public void CsHelper() {}\n", ["Cs display", "Cs marked"], ["Cs helper"]),
            "ATest.kt": ("@Test\nfun `Kt quoted`() {}\n", ["Kt quoted"], []),
            "tests/a.rs": ("#[test]\nfn rs_marked() {}\nfn rs_helper() {}\n", ["Rs marked"], ["Rs helper"]),
            "a_spec.rb": ("# it 'Rb disabled' do\nit 'Rb title' do\nend\n", ["Rb title"], ["Rb disabled"]),
            "tests/a.feature": ("# Scenario: Gh disabled\n  Scenario: Gh title\n", ["Gh title"], ["Gh disabled"]),
            "docs/test-plan.md": ('it("Md example")\n', [], ["Md example"]),
        }
        git(self.tmp, "init", "-q")
        names, missing = [], []
        for file, (text, covered, uncovered) in cases.items():
            write(self.tmp / file, text)
            names += covered + uncovered
            missing += uncovered
        write(self.tmp / "openspec/changes/x/specs/a/spec.md", "".join(f"#### Scenario: {n}\n" for n in names))
        self.assertEqual(run(BASH, SHARED / "check_scenarios.sh", "x", "tests", cwd=self.tmp),
                         (0, "".join(f"no test: {n}\n" for n in missing)))

    def test_scenarios_check_that_cannot_run(self):
        """Silence means "all covered", so a check that did not run must not be silent."""
        write(self.tmp / "openspec/changes/x/specs/a/spec.md", "#### Scenario: One\n")
        code, out = run(BASH, SHARED / "check_scenarios.sh", "x", "tests", cwd=self.tmp)
        self.assertEqual(code, 1)
        self.assertIn("the check did not run", out)

    def test_audit(self):
        spec = importlib.util.spec_from_file_location("token_audit", SHARED / "token_audit.py")
        audit = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(audit)
        for pattern in (audit.FINISHING, audit.FINISHING_SINGLE):
            for call in ("python ~/x/token_audit.py a", "python3 ~/x/token_audit.py a", "bash ~/x/py.sh ~/x/token_audit.py a"):
                self.assertRegex(call, pattern)
            self.assertNotRegex("bash ~/x/py.sh ~/x/inventory.py", pattern)
        self.assertEqual(run(BASH, SHARED / "py.sh", SHARED / "token_audit.py", "--help")[0], 0)

    def test_audit_sources(self):
        spec = importlib.util.spec_from_file_location("token_audit", SHARED / "token_audit.py")
        audit = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(audit)
        for name, inp, expected in (
                ("Read", {"file_path": "C:\\p\\src\\a.ts"}, {"code": 1}),
                ("Bash", {"command": "cat src/a.ts docs/b.md; sed -n 1,9p openspec/specs/c/spec.md src/d.ts"}, {"code": .5, "docs": .25, "specs": .25}),
                ("Bash", {"command": "cat ~/.claude/dpr/shared/grilling.md"}, {"skills": 1}),
                ("Bash", {"command": "git status"}, {"other tools": 1}), ("Agent", {}, {"subagent reports": 1})):
            self.assertEqual(audit.sources(name, inp), expected)
        filled = audit.collections.Counter()
        audit.fill(filled, 70000, 0, [], True)
        audit.fill(filled, 5000, 1000, [(4000, {"code": 1}), (1000, {"docs": 1})], False)
        audit.fill(filled, -100, 50, [], False)
        self.assertEqual(filled, {"start": 70000, "own output": 1000, "code": 2000, "docs": 500, "messages and reminders": 1500})

    def test_audit_finds_sessions(self):
        """The titles of now, and those of older changes, where the work phase of a fix was called "Fix"."""
        spec = importlib.util.spec_from_file_location("token_audit", SHARED / "token_audit.py")
        audit = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(audit)
        phases = audit.FLOWS["fix"]["phases"]
        other = {"z": ("other-bug: Fix", [], "")}
        for titles in (("slow-list: Fix", "slow-list: Propose", "slow-list: Apply"),
                       ("Long title of a report", "Propose: slow-list", "Fix: slow-list")):
            meta = {"a": (titles[0], [], ""), "b": (titles[1], ["a"], ""), "c": (titles[2], ["b"], ""), **other}
            found = audit.find_sessions(meta, "slow-list", phases)
            self.assertEqual(found, {"a", "b", "c"})
            self.assertEqual([audit.session_phase(s, meta, found, phases) for s in "abc"], ["Diagnose", "Propose", "Apply"])
        meta = {"a": ("tidy-ci: Chore", [], ""), "b": ("tidy-ci: Apply", ["a"], ""), **other}
        phases = audit.FLOWS["chore"]["phases"]
        found = audit.find_sessions(meta, "tidy-ci", phases)
        self.assertEqual([(s, audit.session_phase(s, meta, found, phases)) for s in sorted(found)], [("a", "Plan"), ("b", "Apply")])
        meta = {"a": ("api-limits: Spike", [], ""), **other}
        phases = audit.FLOWS["spike"]["phases"]
        releases = {"r1": ("release-1.2.1: Release", [], ""), "r2": ("release-1.2.1: Close", [], ""),
                    "r3": ("release-1.2.10: Release", [], "")}
        found = audit.find_sessions(releases, "release-1.2.1", audit.FLOWS["release"]["phases"], exact=True)
        self.assertEqual(found, {"r1", "r2"})
        found = audit.find_sessions(meta, "api-limits", phases)
        self.assertEqual([(s, audit.session_phase(s, meta, found, phases)) for s in found], [("a", "Research")])


class Learning(TempCase):
    """The journal of findings and the quality counters of the log."""

    def setUp(self):
        super().setUp()
        self.home, self.project = self.tmp / "home", self.tmp / "project"
        self.log = self.home / ".claude/dpr/token-log.jsonl"
        write(self.project / "README.md", "x")
        git(self.project, "init", "-q")
        git(self.project, "add", ".")
        git(self.project, "commit", "-qm", "init")

    def journal(self, what, *args, cwd=None):
        return run(BASH, SHARED / "py.sh", SHARED / "journal.py", "--skill", "dpr-fix", "--phase", "finish",
                   *(args or ("--kind", "overhead", "--by", "user")), cwd=cwd or self.project, text=what)

    def test_journal(self):
        path = self.project / ".dpr/journal.md"
        code, out = self.journal("What: `$HOME` wasn't read,\n12K токенов\nFix: review.md, step 1\n")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.journal("What: second\nFix: b\n")[0], 0)
        self.assertIn("Already", self.journal("What: second\nFix: b\n")[1])
        text = path.read_text(encoding="utf-8")
        self.assertEqual(re.findall(r"^## (\d+) · \d{4}-\d\d-\d\d · dpr-fix · finish · overhead$", text, re.M), ["1", "2"])
        self.assertIn("- What: `$HOME` wasn't read, 12K токенов\n- Fix: review.md, step 1\n- Noticed by: user\n- Skills: ", text)
        self.assertEqual(git(self.project, "status", "--porcelain"), "")
        self.assertEqual((self.project / ".git/info/exclude").read_text().count("/.dpr/"), 1)
        # Refused, and nothing written.
        self.assertNotEqual(self.journal("What: no fix\n")[0], 0)
        self.assertNotEqual(self.journal("What: a\nFix: b\n", "--kind", "typo", "--by", "user")[0], 0)
        self.assertEqual(path.read_text(encoding="utf-8"), text)
        # A linked worktree writes to the main folder.
        git(self.project, "worktree", "add", "-q", self.tmp / "tree")
        self.assertEqual(self.journal("What: third\nFix: c\n", cwd=self.tmp / "tree")[0], 0)
        self.assertIn("## 3 ", path.read_text(encoding="utf-8"))
        self.assertFalse((self.tmp / "tree/.dpr").exists())

    def test_journal_without_git(self):
        folder = self.tmp / "plain"
        folder.mkdir()
        self.assertEqual(self.journal("What: a\nFix: b\n", cwd=folder)[0], 0)
        self.assertTrue((folder / ".dpr/journal.md").exists())

    def audit(self, name, flow, *args):
        key = re.sub(r"[^A-Za-z0-9]", "-", str(self.project))
        write(self.home / ".claude/projects" / key / f"{name}.jsonl", json.dumps(
            {"type": "assistant", "timestamp": "2026-01-01T00:00:00Z", "message": {
                "id": name, "model": "claude-opus", "content": [],
                "usage": {"input_tokens": 1000, "output_tokens": 100}}}) + "\n")
        return run(BASH, SHARED / "py.sh", SHARED / "token_audit.py", name, "--flow", flow, "--sessions", name,
                   "--log", "--size", "S", *args, cwd=self.project, HOME=str(self.home), USERPROFILE=str(self.home))

    def rows(self):
        return {r["name"]: r for r in map(json.loads, self.log.read_text(encoding="utf-8").splitlines())}

    def test_quality(self):
        old = ['{"date": "2026-01-01", "project": "project", "flow": "feature", "name": "old", "usd": 1}',
               '{"project":"other", "flow": "feature", "name": "pay", "usd": 2.50}', 'not json', '[1]']
        write(self.log, "\n".join(old) + "\n")
        code, out = self.audit("pay", "feature", "--review-findings", "5", "--review-serious", "2", "--user-remarks", "0")
        self.assertEqual(code, 0, out)
        self.assertIn("review findings 5 (2 serious), user's remarks 0, questions after the grilling ?", out)
        lines = self.log.read_text(encoding="utf-8").splitlines()
        self.assertEqual(lines[:4], old)  # untouched, to the character
        write(self.log, "\n".join(lines[:2] + lines[4:]) + "\n")

        def quality(name):
            r = self.rows()[name]
            return [r[f] for f in ("review_findings", "review_serious", "user_remarks", "late_questions", "later_fixes")]
        self.assertEqual(quality("pay"), [5, 2, 0, None, 0])
        for _ in range(2):  # a re-run does not count twice
            self.assertEqual(self.audit("pay-twice", "fix", "--fix-of", "pay")[0], 0)
        self.assertEqual(self.audit("pay-slow", "fix", "--fix-of", "pay")[0], 0)
        self.assertEqual(self.audit("old-bug", "fix", "--fix-of", "old")[0], 0)
        self.assertEqual(quality("pay"), [5, 2, 0, None, 2])
        self.assertEqual(self.rows()["old"]["later_fixes"], 1)
        # A re-run without the counters keeps them.
        self.assertEqual(self.audit("pay", "feature", "--late-questions", "3")[0], 0)
        self.assertEqual(quality("pay"), [5, 2, 0, 3, 2])
        code, out = self.audit("api-limits", "spike")
        self.assertEqual(code, 0, out)
        self.assertIn("Single session", out)
        self.assertEqual(self.rows()["api-limits"]["flow"], "spike")
        code, out = self.audit("explain-project-full-2026-01-01", "explain")
        self.assertEqual(code, 0, out)
        code, out = self.audit("release-1.2.1", "release")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.rows()["release-1.2.1"]["flow"], "release")
        self.assertIn('No change "gone"', self.audit("lost", "fix", "--fix-of", "gone")[1])
        for wrong in (["--review-findings", "1", "--review-serious", "2"], ["--user-remarks", "-1"], ["--fix-of", "old"]):
            self.assertEqual(self.audit("pay", "feature", *wrong)[0], 2)


class Retro(TempCase):
    """The bookkeeping of /dpr-retro, on a small repository of skills, two projects and a log."""

    def setUp(self):
        super().setUp()
        self.home, self.repo = self.tmp / "home", self.tmp / "skills"
        write(self.repo / "shared/scripts/journal.py", "")
        self.backlog("| A1 | old |")
        git(self.repo, "init", "-q")
        git(self.repo, "checkout", "-q", "-b", "develop")
        self.commit()

    def backlog(self, *rows):
        write(self.repo / "docs/backlog.md", "# Backlog\n\n" + "\n".join(rows) + "\n")

    def commit(self):
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-qm", "change")
        return git(self.repo, "rev-parse", "--short", "HEAD").strip()

    def journal(self, project, *entries, skills="unknown"):
        path = self.tmp / project / ".dpr/journal.md"
        old = path.read_text(encoding="utf-8") if path.exists() else "# Journal\n"
        for what in entries:
            number = old.count("\n## ") + 1
            old += f"\n## {number} · 2026-01-01 · dpr-fix · finish · error\n\n- What: {what}\n- Fix: f\n- Noticed by: user\n- Skills: {skills}\n"
        write(path, old)
        return path

    def log(self, *changes):
        write(self.home / ".claude/dpr/token-log.jsonl", "".join(json.dumps(
            {"date": "2099-01-01", "flow": "fix", "size": "S", "skills": s, "usd": usd}) + "\n" for s, usd in changes))

    def retro(self, *args, text="", code=0, cwd=None):
        got, out = run(BASH, SHARED / "py.sh", ROOT / "skills/project-flow/dpr-retro/scripts/retro.py", *args,
                       cwd=cwd or self.repo, text=text, HOME=str(self.home), USERPROFILE=str(self.home))
        self.assertEqual(got, code, out)
        return out

    def keys(self, *args):
        return re.findall(r"^\[(\w+)\]", self.retro("read", *args).split("## Waiting")[0], re.M)

    def test_entries_are_taken_once(self):
        one, two = self.journal("one", "ошибка", "b"), self.journal("two", "ошибка")
        before = one.read_bytes()
        keys = self.keys(one, two.parent.parent)
        self.assertEqual(len(set(keys)), 3)
        self.retro("decide", *keys, "--as", "waiting", "--journal", one, "--journal", two, text="one case")
        out = self.retro("read")  # the journals are remembered
        self.assertIn("New entries: 0", out)
        self.assertIn("Waiting for a repeat: 3", out)
        self.assertEqual(one.read_bytes(), before)
        self.journal("one", "c")
        self.assertEqual(len(self.keys()), 1)
        (self.tmp / "moved").mkdir()
        shutil.move(str(self.tmp / "one"), str(self.tmp / "moved/one"))  # decisions follow a moved project
        self.assertEqual(len(self.keys(self.tmp / "moved/one")), 1)
        # A later decision replaces the first.
        self.retro("decide", keys[0], "--as", "declined", text="no")
        self.assertIn("Waiting for a repeat: 2", self.retro("read"))

    def test_verdict_by_repeat(self):
        path = self.journal("one", "a")
        key = self.keys(path)[0]
        self.assertEqual(self.retro("next-id", "A").strip(), "A2")
        accept = ["accept", key, "--id", "A2", "--metric", "repeat", "--after", "2", "--journal", path]
        self.retro(*accept, text="change", code=1)  # no row yet
        self.backlog("| A1 | old |", "| A2 | new |")
        self.retro(*accept, text="change")
        self.assertIn("not done yet", self.retro("verdicts"))
        old = self.commit()
        self.backlog("| A1 | old |")
        done = self.commit()
        self.assertEqual(self.retro("next-id", "A").strip(), "A3")  # never used twice
        self.log((old, 1), (done, 1), (None, 1))
        out = self.retro("verdicts")
        self.assertIn("1 changes since, 1 of an unknown version", out)
        self.assertIn("Verdict: early", out)
        self.log((old, 1), (done, 1), (done + "-dirty", 1))
        self.assertIn("Verdict: helped", self.retro("verdicts"))
        # A repeat counts only if the skills had the change.
        self.journal("one", "a again, old skills", skills=old)
        self.retro("decide", *self.keys(), "--as", "repeat", "--of", "A2", text="same cause")
        self.assertIn("Verdict: helped", self.retro("verdicts"))
        self.journal("one", "a again", skills=done)
        self.retro("decide", *self.keys(), "--as", "repeat", "--of", "A2", text="same cause")
        self.assertIn("Verdict: failed", self.retro("verdicts"))
        self.retro("close", "A2", "--as", "failed", text="came back")
        self.assertIn("No accepted change waits", self.retro("verdicts"))

    def test_verdict_by_number(self):
        path = self.journal("one", "dear")
        self.backlog("| A1 | old |", "| A2 | new |")
        old = self.commit()
        self.log((old, 4), (old, 6))
        self.assertIn("2 changes, average 5.0, from 4 to 6", self.retro("numbers", "--metric", "usd", "--flow", "fix"))
        accept = ["accept", *self.keys(path), "--id", "A2", "--metric", "usd", "--after", "2", "--journal", path]
        self.retro(*accept, text="cheaper", code=1)  # no target
        self.assertIn("before: 5.0", self.retro(*accept, "--target", "3", text="cheaper"))
        self.backlog("| A1 | old |")
        done = self.commit()
        self.log((old, 4), (old, 6), (done, 2), (done, 3))
        out = self.retro("verdicts")
        self.assertIn("Verdict: helped", out)
        self.assertIn("usd: 5.0 → 2.5", out)
        self.log((old, 4), (done, 5), (done, 3))
        self.assertIn("Verdict: failed", self.retro("verdicts"))

    def test_item_never_committed(self):
        path = self.journal("one", "a")
        self.backlog("| A2 | new |")
        self.retro("accept", *self.keys(path), "--id", "A2", "--metric", "repeat", "--journal", path, text="x")
        self.backlog("| A1 | old |")  # done before the row was ever committed
        self.assertIn("ask for its commit", self.retro("verdicts"))
        self.assertIn("Verdict: early", self.retro("verdicts", "--commit", "A2=HEAD"))

    def test_where_it_runs(self):
        self.retro("read", code=1, cwd=self.tmp)
        copy = self.home / ".claude/dpr/repo"
        copy.parent.mkdir(parents=True)
        shutil.copytree(self.repo, copy)
        self.assertIn("installed copy", self.retro("read", code=1, cwd=copy))

    def test_reminder(self):
        path = self.journal("one", *"abcdefgh")

        def add(what):
            return run(BASH, SHARED / "py.sh", SHARED / "journal.py", "--skill", "dpr-fix", "--phase", "finish", "--kind", "error",
                       "--by", "user", cwd=self.tmp / "one", text=f"What: {what}\nFix: f\n", HOME=str(self.home), USERPROFILE=str(self.home))[1]
        self.assertNotIn("/dpr-retro", add("i"))
        self.assertIn("10 entries wait", add("j"))
        self.retro("decide", *self.keys(path)[:5], "--as", "waiting", "--journal", path, text="one case")
        self.assertNotIn("/dpr-retro", add("k"))
        self.assertIn("/dpr-retro", "".join(add(f"l{n}") for n in range(4)))
        # The same words on another day are a repeat, not a duplicate.
        self.assertIn("written to", add("a"))


class Bootstrap(TempCase):
    def setUp(self):
        super().setUp()
        self.project = self.tmp / "project"
        write(self.project / ".gitignore", "ignored.txt\n")
        write(self.project / "ignored.txt", "x")
        write(self.project / "README.md", "x")
        write(self.project / "папка/файл с пробелом.txt", "x")
        write(self.project / "check.py", "import os, sys\nprint('готово')\n"
              "sys.exit(7 if os.path.exists('ignored.txt') or not os.path.exists('папка/файл с пробелом.txt') else 0)\n")
        git(self.project, "init", "-q")
        self.check = f'{"& " if WINDOWS else ""}"{sys.executable}" check.py'

    def verify(self, *args):
        self.temp = self.tmp / "temp"
        self.temp.mkdir(exist_ok=True)
        folder = str(self.temp)
        return run(BASH, SHARED / "py.sh", BOOTSTRAP / "verify-copy.py", *args, cwd=self.project,
                   TMP=folder, TEMP=folder, TMPDIR=folder, PYTHONIOENCODING="utf-8")

    def test_fresh_copy(self):
        code, out = self.verify("--command", self.check)
        self.assertEqual(code, 0, out)
        self.assertIn("(4 files)", out)
        self.assertIn("готово", out)
        self.assertEqual(list(self.temp.iterdir()), [])

    def test_exit_codes(self):
        code, out = self.verify("--setup", "exit 3", "--command", self.check)
        self.assertEqual((code, "готово" in out), (3, False), out)
        self.assertEqual(self.verify("--command", "exit 4")[0], 4)

    def test_keep(self):
        self.verify("--command", self.check, "--keep")
        self.assertEqual(len(list(self.temp.iterdir())), 1)

    @unittest.skipIf(WINDOWS, "no executable bit and no symlinks by default")
    def test_modes_and_symlinks(self):
        write(self.project / "run.sh", "#!/bin/sh\nexit 0\n")
        os.chmod(self.project / "run.sh", 0o755)
        os.symlink("папка", self.project / "link")
        code, out = self.verify("--command", './run.sh && test -L link && test -f "link/файл с пробелом.txt"')
        self.assertEqual(code, 0, out)

    def test_inventory(self):
        before = sorted(self.project.rglob("*"))
        code, out = run(BASH, SHARED / "py.sh", BOOTSTRAP / "inventory.py", "--tools", "git,python,no-such-tool", cwd=self.project)
        self.assertEqual(code, 0, out)
        for text in ("папка/", "repository: yes", "commits: 0", "yes  README.md", "git       git version",
                     "python    Python 3", "no-such-tool MISSING"):
            self.assertIn(text, out)
        self.assertNotIn("yes  LICENSE", out)
        self.assertEqual(sorted(self.project.rglob("*")), before)


class Explain(TempCase):
    """explain.py on a small project: count, build, what goes out of date, what the check refuses."""

    def setUp(self):
        super().setUp()
        self.project = self.tmp / "shop"
        self.pages = self.project / ".dpr/explain"
        write(self.project / "package.json", '{"scripts": {"dev": "node src/main.js"}}')
        write(self.project / "src/main.js", "import { payOrder } from './pay/pay.js'\n\npayOrder(1)\n")
        write(self.project / "src/pay/pay.js", "export function payOrder(id) {\n  return id < 2 && '<b>'\n}\n")
        write(self.project / "src/pay/pay.test.js", "x\n")
        write(self.project / "dist/bundle.js", "x\n" * 9000)
        write(self.project / "docs/adr/1.md", "why")
        git(self.project, "init", "-q")
        git(self.project, "add", ".")
        git(self.project, "commit", "-qm", "init")

    def explain(self, *args):
        return run(BASH, SHARED / "py.sh", EXPLAIN / "explain.py", *args, cwd=self.project)

    def page(self, **sections):
        self.assertEqual(self.explain("init", "project")[0], 0)
        write(self.pages / "project/page.json", '{"title": "Магазин", "summary": "Sells things", "language": "ru"}')
        for name, text in sections.items():
            write(self.pages / f"project/sections/{name.replace('__', '/').replace('_', '-')}.md", text)

    GOOD = {
        "10_overview": "# Overview | A shop in two parts\nSources: `src/main.js`, `package.json`\n\nIt starts in `src/main.js`, see [pay](#modules-pay).\n\n"
                       "```diagram\ntitle: Parts\na: Web | Vue\nb: Pay\nc: Bank\na -> b: order\nb -> c: charge\na -> c\nc -> a: result\n```\n\n"
                       "```sh\nnpm run dev\n```\n\n## Why | One process is enough\n\nSee `docs/adr/1.md`.\n\n| A | B |\n|---|---|\n| `a | b` | 2 |\n",
        "80_modules": "# Modules | One module\nSources: `src`\n\n- one\n  - two\n- three\n",
        "80_modules__1_pay": "# Pay | Takes money by `payOrder()`\nSources: `src/pay`\n\n`src/pay/pay.js:payOrder` pays.\n\n```code src/pay/pay.js 1-3\n```\n",
    }

    def test_inventory(self):
        code, out = self.explain("inventory")
        self.assertEqual(code, 0, out)
        self.assertIn("2 files of code", out)  # neither the test nor dist/
        self.assertIn("left out (1): dist/bundle.js", out)
        for n in range(3):
            write(self.project / f"src/big{n}/a.js", "x\n" * 1400)
        code, out = self.explain("inventory")
        self.assertIn("2 batches", out)
        self.assertIn("src/big1: 1 files", out)
        self.assertIn("1 batches", self.explain("inventory", "--only", "src/big0", "src/pay")[1])
        self.assertEqual(self.explain("inventory", "--only", "src/none")[0], 1)

    def test_build(self):
        self.page(**self.GOOD)
        code, out = self.explain("build", "project")
        self.assertEqual(code, 0, out)
        self.assertEqual(git(self.project, "status", "--porcelain"), "")  # out of git
        html = (self.pages / "project.html").read_text(encoding="utf-8")
        self.assertEqual(html.count("<details"), 4)
        self.assertNotIn("<details open", html)
        self.assertIn("&lt;b&gt;", html)
        self.assertIn("<code>a | b</code>", html)
        self.assertIn("Свернуть всё", html)
        self.assertIn('id="modules-pay"', html)
        self.assertNotRegex(html, r'(src|href)="(?!#)|\{\{')  # nothing is loaded from outside
        text = (self.pages / "project/page.txt").read_text(encoding="utf-8")
        self.assertIn("Web → Pay: order", text)
        self.assertIn("return id < 2", text)

    def test_stale(self):
        self.page(**self.GOOD)
        self.assertEqual(self.explain("build", "project")[0], 0)
        self.assertIn("0 of 3", self.explain("stale", "project")[1])
        write(self.project / "src/new.js", "1\n")
        write(self.project / "lib/other.js", "1\n")
        out = self.explain("stale", "project")[1]
        self.assertIn("1 of 3", out)
        self.assertIn("modules: src/new.js", out)
        self.assertIn("in no section: lib/other.js", out)
        self.assertEqual(self.explain("build", "project")[0], 1)
        self.assertEqual(self.explain("build", "project", "--confirm", "modules")[0], 0)
        self.assertIn("0 of 3", self.explain("stale", "project")[1])
        # A fragment that moved cannot be confirmed, only corrected.
        pay = self.project / "src/pay/pay.js"
        write(pay, "// new\n" + pay.read_text(encoding="utf-8"))
        code, out = self.explain("build", "project", "--confirm", "modules", "modules-pay")
        self.assertEqual(code, 1, out)
        self.assertIn("has moved", out)
        self.page(**{"80_modules__1_pay": self.GOOD["80_modules__1_pay"].replace("1-3", "2-4")})
        self.assertEqual(self.explain("build", "project", "--confirm", "modules")[0], 0)

    def test_check(self):
        body = ("Look at `src/gone.js`, `payNothing()`, `src/main.js:12` and `src/pay/pay.js:refund`.\n\n```sh\nnpm run missing\n```\n\n"
                "[x](#nowhere)\n\n```code src/pay/pay.js 1-9\n```\n\npassword = \"hunter2222\" at 10.1.2.3\n")
        self.page(**{"10_overview": "# Overview | Text\nSources: `src/main.js`, `src/lost`\n\n" + body})
        code, out = self.explain("check", "project")
        self.assertEqual(code, 1, out)
        for part in ("src/gone.js", "payNothing", "line numbers", "does not contain refund", '"missing"', "#nowhere", "it has 3 lines",
                     "a value of a secret", "may the page name 10.1.2.3", "src/lost does not exist"):
            self.assertIn(part, out)
        self.assertNotIn("hunter2222", out)
        for wrong in ("# Overview\nSources: `src`\n", "# Overview | Text\n\nno sources\n", "# Overview | " + "x" * 161 + "\nSources: `src`\n"):
            self.page(**{"10_overview": wrong})
            self.assertEqual(self.explain("check", "project")[0], 1, wrong)
        self.page(**{"10_overview": "# Overview | Text\nSources: `src`\n\n```diagram\ntitle: T\n" + "".join(f"b{n}: B\n" for n in range(10)) + "```\n"})
        self.assertIn("at most 9", self.explain("check", "project")[1])


class Prototype(TempCase):
    RULES = """# Design

## Colours
| Name | Light | Dark | Use |
|---|---|---|---|
| text | `#222` | #eeeeee | body |
| muted | #999999 | #999999 | hints |
| surface | #ffffff | #111111 | page |

### Pairs
| Foreground | Background | Kind |
|---|---|---|
| text | surface | text |
| muted | surface | %s |
"""

    def check(self, *args):
        return run(sys.executable, PROTOTYPE / "check_design.py", *args, cwd=self.tmp)

    def test_contrast_in_every_theme(self):
        write(self.tmp / "design.md", self.RULES % "text")
        code, out = self.check("design.md")
        self.assertEqual(code, 1, out)
        self.assertIn("Light: muted on surface is 2.84, needs 4.5", out)
        self.assertNotIn("Dark", out)
        write(self.tmp / "design.md", (self.RULES % "text").replace("#999999 | #999999", "#666666 | #999999"))
        self.assertEqual(self.check("design.md")[0], 0)
        write(self.tmp / "design.md", (self.RULES % "body") + "| ghost | surface | ui |\n")
        code, out = self.check("design.md")
        self.assertIn("the kind must be one of", out)
        self.assertIn("no colour named ghost", out)

    def test_screens(self):
        write(self.tmp / "design.md", (self.RULES % "ui").replace("#999999 | #999999", "#666666 | #999999"))
        good = '<style>#add { color: #222222; background: #FFF } /* #123456 */</style><a href="two.html#x">2</a><a href="https://example.com">out</a>'
        write(self.tmp / "screens/one.html", good)
        write(self.tmp / "screens/two.html", '<link rel="stylesheet" href="style.css"><svg><path fill="url(#abc)"/></svg>')
        write(self.tmp / "screens/style.css", "p { color: #666 }")
        code, out = self.check("design.md", "screens")
        self.assertEqual(code, 0, out)
        write(self.tmp / "screens/two.html", '<script src="https://cdn.example.com/a.js"></script><a href="gone.html">x</a><p style="color:#abcdef">')
        write(self.tmp / "screens/style.css", "@import url(//fonts.example.com/a.css);")
        code, out = self.check("design.md", "screens")
        self.assertEqual(code, 1, out)
        for part in ("loads https://cdn.example.com/a.js", "gone.html does not exist", "#abcdef is not in", "loads //fonts.example.com"):
            self.assertIn(part, out)

    def test_values_moved_to_the_code(self):
        write(self.tmp / "design.md", "# Design\n\n## Colours\nSee [the theme](../src/theme.css).\n")
        code, out = self.check("design.md")
        self.assertEqual(code, 0, out)
        self.assertIn("skipped", out)


class Lint(TempCase):
    def test_owner_only_in_copyright_line(self):
        repo, home = self.tmp / "work", self.tmp / "home"
        write(repo / "scripts/lint.py", (ROOT / "scripts/lint.py").read_text(encoding="utf-8"))
        write(home / ".claude/dpr/denylist.txt", "jdoe\n")
        owner = "Copyright (c) 2026 jdoe"
        write(repo / "LICENSE", f"MIT License\n\n{owner}\n\nwritten by jdoe\n")
        write(repo / "README.md", f"{owner}\n")
        write(repo / "docs/LICENSE", f"{owner}\n")
        code, out = run(sys.executable, repo / "scripts/lint.py", HOME=str(home), USERPROFILE=str(home))
        self.assertEqual(code, 1, out)
        found = [line.split(": [")[0] for line in out.splitlines() if "[personal]" in line]
        self.assertEqual(sorted(found), ["LICENSE:5", "README.md:1", "docs/LICENSE:1"], out)


if __name__ == "__main__":
    unittest.main()
