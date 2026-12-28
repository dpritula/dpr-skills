# Live systems

Shared by `/dpr-chore` and `/dpr-release` (installed at `~/.claude/dpr/shared/live.md`). Read before the first command that touches a live system. The local development environment is not one: its containers and services are changed freely, except that deleting data (volumes, databases) needs a yes.

## Access

- Use only the access the user has already set up (an ssh alias, a logged-in CLI, a kube or docker context). Never ask for a password, a key or a token, and never copy one. An access that is missing: give the user the exact command to run, and work from its output.
- **Know where you are.** Before the first command of a session, and before every change, show the target by a command (`hostname`, `docker context show`, `kubectl config current-context`, `gh repo view --json nameWithOwner`, the cloud account in use). Not the expected one: stop.
- Only the session that talks to the user touches live systems, never a subagent.

## Reading

State may be read freely: versions, service status, configuration, disk space, settings. Bound the output (`--tail`, `head`, filters). Do not print secrets: list the names of variables, not their values. Users' data and production logs that may hold it need the user's yes first.

## Changing: one step, one yes

For each live step of the plan or of the project's release procedure, in order:

1. **Look again.** Read the state the step starts from. If it differs from the plan, stop and show the difference.
2. **Back up** what the step changes, as planned, and verify the backup: it exists, has a plausible size, and for data it can be read or restored. No verified backup, no step.
3. **Ask** with `AskUserQuestion`, after a text that gives: the target, the exact commands, the effect, the downtime, the way back. Options: do it; I will run it myself; not now. An irreversible step or one with downtime is marked high stakes. The yes covers this step only; an earlier yes, the plan's approval or a general "go on" does not replace it.
4. **Run** exactly what was shown. A changed command needs a new yes.
5. **Check** by the step's check, then that dependent services still work. "The command succeeded" is not a check.
6. **Log** in `live-log.md` in the work folder: time, target, commands, result of the check, how to undo. No secrets.

**A check fails, or anything unexpected happens:** stop. Do not improvise a repair on a live system. Show what is seen and ask: roll back (recommended when service is affected), look for the cause by reading only, or leave it as it is. The rollback runs by the way back written for the step, on a yes, and is checked too.

**A pipeline that changes a live system is a live step as well.** The yes is given before what triggers it (a tag, a merge), and the check looks at the system, not at the green pipeline.

## Where it usually goes wrong

- **Locking yourself out** (ssh, firewall, network, permissions): keep the current session open, test a second connection before closing it, and arm an automatic revert (a timer that restores the old configuration) before the change.
- **Validate before reload:** `nginx -t`, `sshd -t`, `docker compose config`, a dry run or a plan where the tool has one.
- **Databases:** a dump before every change of schema or version; major versions often need a dump and restore, not a new image on the old volume.
- **Containers:** `down -v` and `prune` delete data; note the image digest that runs now, since a tag may have moved.
- **Certificates and DNS:** rate limits and TTL make a quick undo impossible; lower the TTL first.
- **Disk space:** check it before a backup, an image build or a migration.
- **After a restart of the host:** what was started by hand is gone; check that the service starts by itself.
