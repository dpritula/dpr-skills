# Flow: name, work folder, branch

Shared by `/dpr-feature`, `/dpr-fix` and `/dpr-chore` (installed at `~/.claude/dpr/shared/flow/start.md`). Read when the change is about to get its name. How the name is chosen, and whether to ask about it, is in the skill. `<prefix>` is `feat/`, `fix/` or `chore/`.

1. **Check the name.** Kebab-case, and free:
   - no `openspec/changes/<name>`, archived ones included (`openspec/changes/archive/*-<name>`);
   - no local or remote branch `<prefix><name>`;
   - no work folder or brief of this name (below).

   On a clash say what exists, its state in two lines, and ask: continue it, start over, or pick another name.
2. **Create the branch** `<prefix><name>` by `git-flow.md` → Starting work. Do not push. If it cannot be created, follow its "When the branch cannot be created": the user decides.
3. **Mark the roadmap.** Only if the change is a phase of a roadmap with a status column: set its row to `In progress`, nothing else in the file. Without git, back the file up first. The edit stays uncommitted and goes into the first commit of the change. No branch yet: do it when the branch is created.
4. **Report in one line:** the branch, the base and its short hash, or "in place, backup at `<path>`".
5. **Name this session** by `~/.claude/dpr/shared/session-names.md`.

## Work folder

For the brief and working files (evidence, scripts, logs). Inside `.git`, so it never dirties the tree and is never committed.

| Skill | With git | Without git |
|---|---|---|
| `dpr-feature` | one file, `.git/dpr-feature/<name>.md` | - |
| `dpr-fix`, `dpr-chore` | `.git/<skill>/<name>/`, the brief is `brief.md` in it | `~/.claude/<skill>/<key>/<name>/` |

`<key>` is the project folder's absolute path with every character other than a letter or digit replaced by `-`.
