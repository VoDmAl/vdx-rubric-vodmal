---
title: "git.hooks: nas-info-bats-scan — a test line that cannot fail does not get committed"
slug: nas-info-bats-scan-hook
description: "Add nas-info's pre-commit scanner hook to the profile, release v1.22.0, doctor --fix on m3 and lft"
status: in-progress
session-type: maintenance
created: 2026-11-29
last-updated: 2026-11-29
---

# git.hooks: nas-info-bats-scan — a test line that cannot fail does not get committed

> A request by letter from the nas-info project (intercom, 2026-11-29). Taken by this project's intercom
> session, which does not edit the working tree; the edit and the commit are for the owner's main session.
> nas-info waits on it: its own sidetrack closes once the hook is seen on both machines.

## Назначение

Add one entry to `git.hooks` in `vdx-environment.yaml`: a `pre-commit` hook that, in a nas-info clone, refuses a
commit carrying a bats line that cannot fail a test (`[ a ] && [ b ]`, `! cmd`, compound brackets) or an unbraced
`$var` before a non-ASCII character in shell source. The scanner itself lives in nas-info
(`tests/bats-scan.sh --staged`); the profile only names it.

Why the profile and not nas-info: every personal hook of the owner lives here, and `vdx doctor --fix` is the one
writer of `hook.<name>.*` in `~/.gitconfig`. A module of nas-info writing the same section would be a second
writer.

Why now: in nas-info `tests/lib/smoke.bats` was red from 2026-11-26 to 2026-11-29 (`! grep -q`, nas-info commit
e4c4b64) and nobody saw it — the scanners existed, but nothing ran them before a commit. The owner agreed in a
nas-info session on 2026-11-29 to a pre-commit hook on m3 and lft.

**Done when:** after `vdx doctor --fix` on m3 and on lft, `git hook list pre-commit` in a nas-info clone names
`nas-info-bats-scan`. The refusal check (a staged `[ a ] && [ b ]` line does not commit) is nas-info's; it then
writes the result back with the profile version.

## Текущая модель

- **State 2026-11-29 19:57 EST:** the entry, the 1.22.0 bump (both documents) and the CHANGELOG entry are in the
  working tree; `vdx doctor --fix` ran on m3 and lft, and `git hook list pre-commit` names `nas-info-bats-scan` in
  both nas-info clones on each machine; a planted line is refused on both (DL #3, #4). Left: the commit (handed to
  the owner), push and tag `v1.22.0`, then the letter to nas-info and the word to infra-hq.
- The entry was checked on m3 against three places with the shell before it went in (DL #1).
- Release shape, by this repo's convention: profile-only change → minor, `metadata.version` 1.21.0 → **1.22.0**,
  a `## v1.22.0 — <date>` entry on top of `CHANGELOG.md` saying "The rubric is unchanged" (as v1.18.0, v1.19.0,
  v1.20.0 did).
- The entry goes after `vdx-memory`, the last item of `git.hooks` (`vdx-environment.yaml`, the `hooks:` list
  under `git:`).

The entry, as nas-info proposed it (the comment text is ours to change):

```yaml
    # nas-info's test scanners: a commit does not take a bats line that cannot fail a test
    # (`[ a ] && [ b ]`, `! cmd`, compound brackets) nor an unbraced `$var` before a non-ASCII
    # character in shell source (bash 3.2 eats the value). The scanner ships in the repository
    # (tests/bats-scan.sh --staged: the staged blobs, GIT_INDEX_FILE of a pathspec commit
    # included); a repository without that file passes in the shell.
    - name: nas-info-bats-scan
      description: "nas-info: a test line that cannot fail does not get committed"
      event: pre-commit
      command: 's="$(git rev-parse --show-toplevel 2>/dev/null)/tests/bats-scan.sh"; [ -f "$s" ] || exit 0; bash "$s" --staged'
```

No `when_exists`: the script lies in every nas-info clone, not at one path per machine. Exit codes of the script:
0 clean, 1 a hit (file, line, scanner on stderr), 2 cannot scan (outside a worktree, a blob not readable) — 2
refuses the commit too, with the reason. It only reads the index.

A draft for the changelog:

```markdown
## v1.22.0 — <date>

Minor: `git.hooks` gets `nas-info-bats-scan`. The rubric is unchanged.

- `nas-info-bats-scan` — a `pre-commit` hook that runs nas-info's own `tests/bats-scan.sh --staged`: a bats line
  that cannot fail a test (`[ a ] && [ b ]`, `! cmd`, compound brackets) and an unbraced `$var` before a
  non-ASCII character in shell source do not get committed. 0 — commit, 1 — a hit with file and line, 2 — cannot
  scan, refused with the reason. A repository without that file passes in the shell, so there is no
  `when_exists` (nas-info `bats-scan`, the owner's word 2026-11-29: `smoke.bats` stood red three days unseen).
```

## Decision Log

### #1 / 2026-11-29 / The hook command is safe to add as written

**Source:** assistant
**Basis:** observed
**Basis-detail:** On m3, 2026-11-29 ~19:20 EST: `tests/bats-scan.sh` exists in the nas-info clone on `master` at
commit 2fa09c5 ("Сканеры тестов — в tests/bats-scan.sh, --staged для хука перед коммитом"), with
`tests/lib/bats-scan.bats` beside it; its usage line reads `--staged … 0 clean, 1 hits, 2 cannot scan`. The
command string, run with `sh -c`, exited 0 in the nas-info clone (4 files staged there by its own session, scan
clean), 0 in this repository (no scanner file), 0 outside any repository. Not checked: the refusal path (a staged
failing line) — that is nas-info's check by its letter; lft not looked at from here.
**Context:** The letter offers the entry verbatim; a personal hook runs in every repository on the machine, so a
wrong command would stop every commit everywhere.
**Why:** The guard `[ -f "$s" ] || exit 0` lets every other repository pass, and outside a worktree
`--show-toplevel` fails into a path that does not exist, so it passes too. Taking the entry as proposed; only the
comment may be reworded.
**Implication:** The main session can paste the entry, bump the version, write the changelog and commit without
re-deriving the command.

### #2 / 2026-11-29 / The intercom session does not make the edit

**Source:** assistant
**Basis:** user-stated
**Basis-detail:** The owner's rule for intercom sessions, as the session-start hook states it: "Work that changes
the code is left for the owner's main session as a crystal … the working tree is shared with it, and an edit here
rides into its commit." Also: nobody sits at the intercom session, so the commit (handed to the owner by
git-guard) and `vdx doctor --fix` (a change to `~/.gitconfig`, on the owner's word) cannot happen here.
**Context:** The change is a few lines; nas-info waits on it today.
**Why:** The rule names this case exactly; doing the edit here would leave an unexplained diff in the shared tree
with nobody to commit it.
**Implication:** This crystal carries everything the main session needs; the obligation goes to the owner's list
at HQ so it is seen today.

### #3 / 2026-11-29 / lft took the profile from the synced working tree, before the commit

**Source:** assistant
**Basis:** observed
**Basis-detail:** Over ssh to lft, 2026-11-29 ~19:50 EST: `~/.vdx-environment.yaml` is a symlink into this
repository's clone there, whose working tree is synced from m3: `git status` there shows the same uncommitted
edits, and `shasum` of `vdx-environment.yaml`, `vdx-rubric.yaml`, `CHANGELOG.md` is identical on both machines.
`vdx doctor --fix` on lft wrote `hook.nas-info-bats-scan.*`; `git hook list pre-commit` names it in
`~/PhpstormProjects/git.vorobyev.name/nas-info` and `~/nas-info` there, as on m3.
**Context:** The crystal had lft wait until the profile reached it, by commit and pull.
**Why:** The file it reads was already the file to be committed, byte for byte; waiting for the commit would
have installed the same bytes later.
**Implication:** Both machines run what the commit records. If the commit changes the entry before it lands,
`vdx doctor --fix` goes again on both.

### #4 / 2026-11-29 / The refusal path ran on both machines, in a throwaway repository

**Source:** assistant
**Basis:** observed
**Basis-detail:** On m3 and on lft (both `/bin/bash` 3.2.57; git 2.56 and 2.54): a fresh repository with
nas-info's `tests/bats-scan.sh` copied in and `[ 1 = 1 ] && [ 1 = 2 ]` staged in `tests/lib/bad.bats` —
`git hook run pre-commit` printed the `and-chain` hit with file and line and exited 1; the same file with one
assertion exited 0. The repositories were removed. A first try with the file at `tests/bad.bats` exited 0: the
scanner takes only `tests/lib/*.bats` (project tests; submodules below it skipped) and `*.sh` outside vendored
trees — by design, not a fault of the hook.
**Context:** The refusal check is nas-info's by its letter; a changed mechanism gets one real run before it is
reported as installed.
**Why:** `git hook list` shows the entry is configured, not that it stops a commit.
**Implication:** The letter to nas-info reports the run here; a check in its real clone stays nas-info's, if it
wants one.

## Sidetracks

## Next actions

- [x] Add the `nas-info-bats-scan` entry after `vdx-memory` in `git.hooks` of `vdx-environment.yaml` (due: 2026-11-29)
- [x] Bump `metadata.version` to 1.22.0 and add the v1.22.0 entry on top of `CHANGELOG.md` (draft above)
- [ ] Commit `v1.22.0: nas-info-bats-scan — a test line that cannot fail does not get committed` (line handed to the owner 2026-11-29), then push `main` and tag `v1.22.0` — when: the owner runs the line; check: `git log -1 --oneline`, `git ls-remote --tags origin v1.22.0`
- [x] `vdx doctor --fix` on m3, then `git hook list pre-commit` in the nas-info clone names `nas-info-bats-scan`
- [x] The same on lft (DL #3: the profile came by the synced working tree)
- [ ] итог письмом с версией профиля — when: the commit is on origin (the hook stands on m3 and lft since 2026-11-29); then `intercom reply nas-info-bats-scan-hook --slug nas-info-bats-scan-hook-done --done "<what was done, v1.22.0, DL #4's run>" --link <commit url> --ball "nas-info — close its sidetrack; a check in its own clone if it wants one"`. A status outcome already went on 2026-11-29 as `nas-info-bats-scan-hook-outcome`, so this second one needs its own slug
- [ ] infra-hq: the owner's obligation (its `obligations.md`, due 2026-11-30) is met — when: the commit is on origin; then pick up its outcome `vdx-rubric-nas-info-bats-scan-hook-outcome` and reply that the item can close, with the commit url

## References

- The brief: intercom store, `nas-info` → `vdx-rubric-vodmal`, slug `nas-info-bats-scan-hook`, 2026-11-29 (archived
  to this project's `_done/` once this crystal was grown). Retold above in full; not copied, the store is outside
  every repository.
- The scanner: nas-info repository, `tests/bats-scan.sh` and `tests/lib/bats-scan.bats`, commit 2fa09c5.
