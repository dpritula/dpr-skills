# Templates

In the artifact language, except the notes for users.

## `docs/release.md`

At most two screens. Commands as they really run, with names of environments instead of hosts. What nobody has carried out yet is marked `(not proven)`, what is undecided `open`; the first release takes the marks off.

```markdown
# How <project> is released

Path: <full | light: why> · Version: <SemVer | YYYY.M.N>, kept in <file | the tag only> · Deploy starts on: <the tag | the merge into main> · Adapter: <container-server | none>

## Environments
| Name | What it is for | How to reach it |
|---|---|---|
| production | <..> | <alias or context the user has set up> |
| checking | <..> | <..> |

## Delivery
- Artifact: <what, where, how it is identified>
- Settings and secrets: <where; the file that names them>
- Migrations: <how and when>
- Which version runs: `<command>` · Alive: `<command>` → <expected>
- Outside review: <none | which, usual duration>

## Gates
The default gates of `/dpr-release`, and:
- Added: <gate>: <closed when>
- Struck: <gate>: <reason>

## Steps
1. <action> · Do: `<command>` · Check: `<command>` → <expected> · Back: <how | irreversible: what protects us> · Downtime: <..>

## Main scenario
<the steps of a user on the live system, with which test account, and what to clean up>

## After the release
Window: <duration>
| Signal | Where to read it | Usual | Roll back when |
|---|---|---|---|
Reaches us by itself: <which signal, how>

## Way back
<steps with checks; how long it takes; until when it works; last rehearsed: <date>, <where>> <or what takes its place>

## Missing
- <what> · holds open: <gate> · <command that closes it>
```

## `docs/releases.md`

The newest entry on top, about ten lines. It says what a later reader cannot get from git; the changes themselves stay in the changelog. In a public repository no income, no number of users and nothing about a hole that is still open, unless the user wants it there.

```markdown
# Releases

## <version> (<date>) <hotfix>
- Changes: <one line; link to the changelog or the pull request>
- Checked by: <the gates in a few words> · Accepted risks: <risk: what we do then | none>
- Way back: <to which version, how | none: what takes its place>
- Outcome: <healthy after <window> | rolled back on <date>: which threshold | ended early>
- Went wrong: <what, and what was changed so that it does not come back | nothing>
- Signals: <signal: number, period, meaning → who takes it> <or: everything as planned>
```

`Outcome`, `Went wrong` and `Signals` are written at the close; before that the lines are absent.

## `state.md`

```markdown
Release <version> · <waits for the merge | rolling out | observing | rolled back>
Pull request: <url> · Branch: <release/.. | hotfix/..> @ <hash> · Runs now: <version, digest>

Decided: <date>; accepted risks: <..>; steps of chores: <name: before | after the deploy, done or not>
Artifact: <version, digest or hash, where it was checked and how>
Window: <start> – <end> · Next look: <when, at what>

| Signal | Before the release | First reading | <later readings> |
|---|---|---|---|
```
