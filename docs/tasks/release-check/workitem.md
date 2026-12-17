---
title: "Release check: versions, tags and CHANGELOG headings agree before a commit lands"
slug: release-check
description: "Catch a release whose metadata.version, tag or CHANGELOG heading disagree; the owner picks the form"
status: in-progress
session-type: maintenance
created: 2026-12-17
last-updated: 2026-12-17
---

# Release check: versions, tags and CHANGELOG headings agree before a commit lands

> Item 2 of a letter from the vdx project (intercom `changelog-v1-22-header-lost`, 2026-12-07): the v1.23.0 commit
> replaced the `## v1.22.0` heading instead of adding one above it, and nothing in this repository noticed. Item 1,
> the heading itself, is back in v1.24.0 (66d4db6, 2026-12-17); the letter is answered
> (`changelog-v1-22-header-lost-outcome`). Grown by `/vdm:wrap --clear` so the open item survives the session.

## Назначение

One check that refuses a state where the release documents disagree:

- `metadata.version` in `vdx-rubric.yaml` equals the one in `vdx-environment.yaml` (README: one tag versions both);
- the top `## vX.Y.Z — <date>` heading of `CHANGELOG.md` equals that version;
- every git tag `v*` has its own `## v… ` heading in `CHANGELOG.md`.

Success: the v1.23.0 mistake (`git show fd473f8 -- CHANGELOG.md`: `-## v1.22.0` / `+## v1.23.0`) would have been
refused at its commit. The repository has no CI and no hook of its own today.

## Текущая модель

- Nothing is built. The form is the owner's choice, not yet made: a `pre-commit` hook (personal `git.hooks` in
  `vdx-environment.yaml`, as nas-info's scanner, or a repository-local hook) or GitHub Actions on push.
- Offered to the owner in the session of 2026-12-17 (the 600K auto-compact window work, off its topic); no answer
  before the session ended.

## Decision Log <!-- crystal-lint: optional -->

### #1 / 2026-12-17 / The check waits for the owner's choice of form

**Source:** assistant
**Basis:** user-stated
**Basis-detail:** the vdx letter ends item 2 with «Форму выбирать вам»; the owner was offered the check on
2026-12-17 and said nothing on it before `/vdm:wrap --clear`.
**Context:** a commit-time hook stops a bad release before it exists; Actions only reports after the push, but
needs nothing installed on m3 and lft.
**Why:** both are cheap; which one fits the owner's set of machines is the owner's call, and building one unasked in a
public repository would be work the owner may not want.
**Implication:** the first Next action is a question to the owner, not code.

## Sidetracks

## Next actions

- [ ] vodmal — choose the form of the check: a pre-commit hook or GitHub Actions on push (source: vdx letter
      `changelog-v1-22-header-lost`, item 2)
- [ ] Build the chosen check; prove it refuses the v1.23.0 state (a CHANGELOG where `## v1.22.0` is replaced) and
      passes the current tree

## References

- vdx letter `changelog-v1-22-header-lost` (intercom, 2026-12-07) and its answer
  `changelog-v1-22-header-lost-outcome` (2026-12-17) — in the intercom store, outside this repository.
- `git show fd473f8 -- CHANGELOG.md` — the lost heading; `66d4db6` — the fix.
