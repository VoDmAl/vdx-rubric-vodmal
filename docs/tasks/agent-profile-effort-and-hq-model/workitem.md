---
title: "Agent profile: xhigh effort for every session, Chrome for content projects, the HQ window on a new model"
slug: agent-profile-effort-and-hq-model
description: "Release three profile changes asked by letter: --effort xhigh, content-chrome, the HQ model signal"
status: in-progress
session-type: maintenance
created: 2026-12-27
last-updated: 2026-12-28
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

**С чего браться (2026-12-28):**

1. Take the answers that came: `/vdm:intercom check --all` — the 600K window for Opus 5.6 (infra-hq passes the
   owner's word by 2026-12-30), the signal in vdx
2. On 2027-01-11, the review of v1.28.0 by DL #5

Four releases are out and pushed: v1.25.0 `content-chrome` (3bf7a45), v1.26.0 `--effort xhigh` (f1be370), v1.27.0
`intercom-effort` (5ebc474), v1.28.0 `content-without-owner-chrome` (668ff11), which replaces the first.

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

### #3 / 2026-12-27 / Intercom sessions run at high

**Source:** user
**Basis:** user-stated
**Basis-detail:** the owner's idea of a lower level for some focused or intercom sessions, then «да» to the proposal of
the vdx session: HQ, plain and focused at xhigh, intercom at high, one focused start at its own level by a new key of
`vdx ai`. Read in that session's dialogue; the letter is `intercom-effort-high`.
**Context:** it came after v1.26.0 was pushed, so it is a release of its own, v1.27.0.
**Why:** nobody sits at an intercom session, and medium is the level the owner found too weak.
**Implication:** the profile rule `intercom-effort`; the key `--effort` of `vdx ai` is made in vdx.

### #4 / 2026-12-27 / The HQ window signal is a line of `vdx ai --check`

**Source:** assistant
**Basis:** observed
**Basis-detail:** probes in print mode on Claude Code 2.1.358: the `SessionStart` input has `model` with source `compact`,
not with `startup` or `resume`; `UserPromptSubmit` has none. An interactive session was not probed.
**Context:** the place was left to this project (letter `hq-model-without-compact-window`).
**Why:** `--check` already runs at every start, resume and compaction, knows the HQ mode and reads the profile;
`vdx doctor` does not see a session's model. After `resume` the model comes from the transcript's last answer; a new
conversation stays silent until its first compaction.
**Implication:** the code is vdx's: brief `vdx/hq-model-without-window-signal`. The list of models comes from the
profile, so an answer about Opus 5.6 changes nothing in it.

### #5 / 2026-12-27 / A content project opens pages in Playwright, not in the owner's Chrome; the effect is measured

**Source:** user
**Basis:** user-stated
**Basis-detail:** the owner, asked to choose between `--no-chrome` and `--chrome`: «Как скажешь, тут сложно мне что-то
разумное тебе ответить. Главное измерять эффект принятого решения чтобы пересмотреть если решение неверное или если
появятся иные возможности в будущем». The choice is the assistant's, the measuring is the owner's condition.
**Context:** Sidetrack #1. On 12-25 the owner had asked for the Chrome extension for this work.
**Why:** the agent reads other people's pages without permission prompts; the owner's Chrome holds their logins, and
no setting ties a session to a clean profile.
**Implication:** v1.28.0 (668ff11). Measured by `references/browser-use.py` from the transcripts, outside pages only.
Before the change, 2026-12-14 to 12-27 on m3:

| Browser | Opened | Refused |
|---|---|---|
| Chrome | 58 | 1 (2%, ebay.com) |
| Playwright | 1 | 0 |
| WebFetch, for comparison | 68 | 17 (25%) |

Looked at again if Playwright is refused by more than 10% of the pages or by 3 sites that Chrome opens, if the content
agent names a page it needed and could not read, or if Claude Code learns to tie a session to a Chrome profile. Fewer
than 20 openings by the review: too few to judge, two more weeks.

## Sidetracks

### #1. `content-chrome` gives an agent that reads untrusted pages the owner's signed-in Chrome

An automated review of the push flagged it (2026-12-27): `--chrome` with `--dangerously-skip-permissions`, and the class
is read from the repository's own `mise.toml`. The first half holds: a page can carry instructions, and the browser
has the owner's logins. `obsidian-vault-chrome` has the same mix since 2026-11-15, there on purpose: it needs the
logins. The rule stays, the owner asked for it; one project has the class today. A Chrome profile without logins for
content projects was offered; the owner said yes in this session on 2026-12-27.

Checked after that yes, on Claude Code 2.1.358: a second profile of the same Chrome does not hold.
- The docs name no way to tie a session to a Chrome profile. `CLAUDE_CHROME_PAIRED_DEVICE_ID` exists, undocumented:
  from settings it is ignored (a line in the debug log), and the profile format of vdx has no environment key.
- With a made-up id in the environment the session took the one connected browser, the main Chrome, without a word:
  with the clean profile closed, the agent is back among the logins.
- `claudeInChromeDefaultEnabled` is true on m3: a session has the Chrome tools without `--chrome` too, so taking the
  rule away changes nothing; `--no-chrome` does turn them off (0 Chrome tools, Playwright's stay).

What holds: `--no-chrome` in the rule, and pages open in the browser of the Playwright MCP, a profile folder of its
own outside the owner's Chrome. nycgovparks.org and lnt.org give a script 403 and open there; so do
scoutingnnj.org and alltrails.com. In the week from 12-20 the content project opened only public sites in Chrome.

### #2. `vdx ai` takes words of the first prompt for flags

A session whose first prompt names `--effort xhigh` is reported as matching the profile without having the flag:
`missingArgs` reads the whole command line. Brief `vdx/missing-args-reads-prompt`;
fixed in vdx 55fc771, out with CLI 0.87.0.

## Next actions

- [x] Release `content-chrome`: v1.25.0, 3bf7a45, pushed 2026-12-27
- [x] Release the effort flag: v1.26.0, f1be370, pushed 2026-12-27; a real start with the flags of the profile ran at
      xhigh on Sonnet 5.6
- [x] Intercom sessions at high: v1.27.0, 5ebc474
- [x] The profile on lft: 1.28.0 there on 2026-12-28 12:14 EST, the same file as HEAD, Syncthing caught up. Of the 22
      agent sessions seen running there, 18 have `--effort`; four resumed at 08:49 EST do not and take it on their next
      start (global-auth-gap, two of limeflow, vdx)
- [x] `--no-chrome` for content projects: v1.28.0, 668ff11; t23b-content and infra-hq told by letter
- [ ] Review of v1.28.0 by DL #5 (due: 2027-01-11): `python3 references/browser-use.py t23b-content <the day its sessions
      first ran with --no-chrome> --own t23b.org`, t23b-content's own list of refusals (in its
      `docs/tasks/trail-pages/workitem.md`, empty on 2026-12-27), and the Chrome page of the Claude Code docs;
      letter: content-browser-review
- [ ] `hq-idle-compaction`: give Opus 5.6 the 600K window, or leave it on "auto" — when: the owner answers the
      question asked on the letter `hq-model-without-compact-window`; check: `/vdm:intercom check --all`
- [x] The signal for an HQ session on a model with no window: place chosen (DL #4), brief sent to vdx
- [ ] The signal is built — when: vdx replies to `hq-model-without-window-signal`; check: `/vdm:intercom check --all`

## References

- Letters in the intercom store, outside this repository: `effort-flag-in-agent-profile` (2026-12-27),
  `content-chrome-profile-rule` (2026-12-25), `hq-model-without-compact-window` (2026-12-20).
- The probe transcripts were not kept: the table carries what they showed, and each case is one short command.
