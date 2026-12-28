---
title: "Agent profile: xhigh effort for every session, Chrome for content projects, the HQ window on a new model"
slug: agent-profile-effort-and-hq-model
description: "Release three profile changes asked by letter: --effort xhigh, content-chrome, the HQ model signal"
status: ready
session-type: maintenance
created: 2026-12-27
last-updated: 2026-12-27
---

# Agent profile: xhigh effort for every session, Chrome for content projects, the HQ window on a new model

> Three letters in this project's inbox, all about `vdx-environment.yaml`, taken by its intercom session on
> 2026-12-27. That session writes no code: it ran the checks and left the change here, ready to apply.

## Назначение

- `effort-flag-in-agent-profile` (infra-hq, waited on): every session starts with `--effort xhigh`. Claude Code keeps
  the effort per model, so each new model starts at its own default (medium for Opus 5.6) until the owner notices.
- `content-chrome-profile-rule` (t23b-content): take over the uncommitted rule `content-chrome` and release it.
- `hq-model-without-compact-window` (infra-hq): say so when an HQ session runs on a model that `hq-idle-compaction`
  has no window for.

Success: the first two are released and pushed, the third has a signal that names the model, and each letter is
answered with `reply`.

## Текущая модель

**С чего браться (2026-12-27):**

1. Commit the rule `content-chrome`, already in the working tree, as a release of its own (v1.25.0)
2. Add `--effort, xhigh` to `agent.args` with its comment, as the next release (v1.26.0); answer the letter
3. The HQ window and the signal for a new model, by the owner's answer

- `--effort xhigh` holds in every case tried on 2026-12-27 (Claude Code 2.1.358), effort read from the transcript:

  | Case | Model | Effort |
  |---|---|---|
  | new, no flag | Sonnet 5.6 (no level saved) | medium |
  | `--continue` of that conversation with the flag | Sonnet 5.6 | xhigh |
  | `--continue` again, no flag | Sonnet 5.6 | medium |
  | `--continue` with the flag, another model | Haiku 5.5 (no level saved) | xhigh |
  | `/model` mid-session, print mode, flag at the start | Opus 5.6 → Sonnet 5.6 → Haiku 5.5 → Opus 5.6 | xhigh in all four |
  | `/model` picker, `s`, interactive session, flag at the start | Opus 5.6 → Sonnet 5.6 | xhigh |

- `vdx ai --dry-run` (vdx 0.86.0) on a copy of the profile with both changes builds the right commands: a plain
  start with `--resume <id>`, `--hq` of an echelon consumer, `--focused` of a content project (there `--chrome` too,
  `content-chrome` in `matched`).
- The HQ is past the model change already. `claude -p /autocompact` with the rule's settings says 600k for Opus 5.5
  and "auto (400k tokens)" for Opus 5.6 and Fable 5.2. The two HQ sessions live on m3 run on Opus 5.6.

## Decision Log <!-- crystal-lint: optional -->

### #1 / 2026-12-27 / A flag, not an environment variable

**Source:** assistant
**Basis:** observed
**Basis-detail:** the table above. The precedence (variable, then the choice in the session, then `--effort`, then
saved settings) is from a summary of code.claude.com/docs/en/model-config.md, not tried here: `/effort` in a session
started with the flag was not run.
**Context:** infra-hq proposed `--effort` in `agent.args`; `CLAUDE_CODE_EFFORT_LEVEL` and `--settings` also gave xhigh.
**Why:** the variable outranks `/effort`, so the owner could not change the level inside a session.
**Implication:** one line in the profile sets the level for every model, new ones included.

### #2 / 2026-12-27 / Two releases, not one

**Source:** assistant
**Basis:** user-stated
**Basis-detail:** the infra-hq letter asks not to mix `content-chrome` with the effort commit; the t23b-content letter
says whose the edit is and hands it over. That the owner reads it the same way was not asked.
**Context:** both edits are in one file.
**Why:** each has its own origin and can be taken back alone.
**Implication:** `content-chrome` first, since it lies in the working tree; then the effort flag.

## Sidetracks

## Next actions

- [ ] Release `content-chrome` (v1.25.0): the version in both files, a CHANGELOG heading above v1.24.0, tag, push;
      `reply` to `content-chrome-profile-rule`
- [ ] Release the effort flag (v1.26.0): `args: [--dangerously-skip-permissions, --effort, xhigh]` and a comment: why
      the flag, why not the variable, that the level changes in this one line; `reply` to
      `effort-flag-in-agent-profile` with the commit, the table above and whether the profile reached lft
- [ ] `hq-idle-compaction`: give Opus 5.6 the 600K window, or leave it on "auto" — when: the owner answers the
      question asked on the letter `hq-model-without-compact-window`; check: `/vdm:intercom check --all`
- [ ] The signal for an HQ session on a model with no window in the rule: choose the place (the vdx plugin's
      session-start line, which already compares a session's flags with the profile, is the first candidate; not
      looked into) and build it or send the brief to its owner; `reply` to `hq-model-without-compact-window`

## References

- Letters in the intercom store, outside this repository: `effort-flag-in-agent-profile` (2026-12-27),
  `content-chrome-profile-rule` (2026-12-25), `hq-model-without-compact-window` (2026-12-20).
- The probe transcripts were not kept: the table carries what they showed, and each case is one short command.
