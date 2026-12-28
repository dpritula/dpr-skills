# Readiness gates

Read at step 3. `docs/release.md` may add gates of its own and may strike one with a reason; it may not strike the three marked **fixed**. A gate that does not apply (no migration, no store) is named as such in one line.

| Gate | Closed when | Full | Light | Hotfix |
|---|---|---|---|---|
| Checks | the project's whole check is green on the commit that is released | x | x | x |
| Contents | everything in it is finished, or invisible and harmless | x | x | only the fix is in it |
| Back-merge | `main` is contained in `develop` | x | x | `main` is what runs, or the user settled the difference |
| **Artifact, fixed** | the procedure delivers what was checked: one build, known by a digest, a hash or, where the platform builds, the commit | x | x | x |
| **Migrations and data, fixed** | there is a backup from before the migration, verified as `~/.claude/dpr/shared/live.md` says. No migration: does not apply | x | - | x |
| **The way back, fixed** | it is written down and ran at least once; or the release is named irreversible, with what takes the place of a rollback | x | x | x |
| Compatibility | the running version works on the new schema and with the new settings (below) | x | - | x |
| Restore | a backup was restored somewhere, since the last change of the way it is made | x | - | - |
| Settings | every new variable and secret is present in production, by name | x | x | x |
| Observation | each threshold can be read now, and one signal reaches the user by itself | x | - | x |
| Contracts | clients, integrations and older app versions still in use keep working | x | - | x |
| Texts and law | wording by `docs/design.md`; licences of new dependencies; privacy text if other data is collected | x | - | - |
| Store or registry | its current requirements, looked up now; the forms and pictures; the build number is higher | x | x | x |
| The moment | someone is there for the first hours; no deadline, holiday or event of the users in the way | x | - | - |

**Accepting a risk:** any gate but the fixed ones, by the user, in the words "what may happen, to whom, what we do then". It goes into the pull request and the record. The same risk accepted three times in a row is not a risk but a missing part: propose `/dpr-chore`.

**A hotfix** is short, not blind: what it leaves out is what the fix cannot have changed.

## Migrations in two steps

The version that runs must work on the schema of the next one, otherwise a rollback breaks and so does every moment when both run.

1. This release adds: a new column or table, filled and written along with the old one.
2. A later release removes the old one, when nothing reads it and nobody would go back beyond the first.

A rename or a change of type is an addition and a removal. A migration that drops, renames or narrows what the running version uses keeps the Compatibility gate open: split it by `/dpr-fix` or `/dpr-feature`, or accept downtime and the loss of the way back by name.
