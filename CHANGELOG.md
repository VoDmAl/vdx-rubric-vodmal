# Changelog

## v1.29.0 — 2027-01-02

Minor: a site's axes ask for the thing itself, not for the file another stack keeps it in. The profile is unchanged.

Audit told sites without Traefik, or on Laravel, Symfony or WordPress, to add files and packages for the predicate's
sake. Needs vdx 0.90: an older one refuses this file by name (`vdx audit` scores with the set bundled in it, so nothing
changes there until the upgrade).

- `shared-infra-drift` applies only where there is a local copy of Traefik (`misc/traefik-global`): its description said
  so, the condition was missing.
- `shared-infra` L1 takes a service behind Traefik (`traefik.enable`), which publishes no `ports:`.
- `reproducibility` L1 takes the task `up`: the level is "starts with one command", Docker or not.
- `observability` L2 takes `laravel/framework` and `symfony/monolog-bundle`, which bring monolog; L3 takes
  `sentry/sentry-laravel`.
- `secrets-config` L2 takes Symfony's own sample: a committed `.env` with `.env.local` in `.gitignore`.
- `site-deploy` L2 takes a smoke test of the site's pages at the manifest's `url` (`deploy_smokes_url`), not only
  `/healthz`; L3 asks for a call of the task `rollback` (`deploy_calls_task`), not for the word: a comment had it, and so
  did a call of `deploy:rollback`, which Deployer 7 does not have. The hint names `invoke('rollback')`.
- `site-share-card` L1 takes the tags on the live home page (`live_share_card: { check: tags }`): a CMS prints them from a
  plugin that is not in git. Offline the level is then "not checked", not L0.

Measured with `VDX_OFFLINE=1 vdx audit --rubric` before and after on eleven checkouts (ten projects): only the axes above
moved, no project's overall level did.

## v1.28.0 — 2026-12-27

Minor: a content project's agent no longer reaches the owner's Chrome. The rubric is unchanged.

- Profile rule `content-without-owner-chrome` replaces `content-chrome`: `--no-chrome` instead of `--chrome`; public
  pages open in the browser of the Playwright MCP, a profile folder of its own. The agent reads other people's pages
  without permission prompts, and the owner's Chrome holds their logins. A second Chrome profile was tried first and
  does not hold: Claude Code 2.1.358 cannot be tied to one and takes whichever is connected. Checked: `--no-chrome`
  leaves 0 Chrome tools and keeps Playwright's; four sites open in it, two of which give a script 403. The effect is
  measured and looked at again on 2027-01-11 (`docs/tasks/agent-profile-effort-and-hq-model`). A running session
  takes it on its next start.

## v1.27.0 — 2026-12-27

Minor: a project's intercom session runs at high effort. The rubric is unchanged.

- Profile rule `intercom-effort` (`session: intercom`): `--effort high` after the `--effort xhigh` of `agent.args`;
  HQ, plain and focused sessions stay at xhigh. Of two flags Claude Code 2.1.358 takes the last: a probe with both
  ran at high by its transcript. `vdx ai --dry-run` (vdx 0.86.0) gives the second flag to `--intercom` alone. Not
  measured: the quality of an intercom session's work at high. Needs vdx 0.67: an older one skips `session` and
  gives high to every session. The owner's word 2026-12-27 (vdx `intercom-effort-high`).

## v1.26.0 — 2026-12-27

Minor: every session starts at xhigh effort, whatever the model. The rubric is unchanged.

- `agent.args` gets `--effort xhigh`. Claude Code keeps the effort per model, so each new model started at its own
  default: Opus 5.6 ran at medium from 2026-12-22 until it was noticed on 12-27. Checked on Claude Code 2.1.358, the
  effort read from the transcripts: a model with no saved level goes from medium to xhigh; `--continue` with the
  flag and `/model` inside the session keep xhigh. `vdx ai --dry-run` (vdx 0.86.0) builds the command for a plain
  start, `--hq` and `--focused`. A flag, not `CLAUDE_CODE_EFFORT_LEVEL`: by the docs the variable outranks
  `/effort`. A running session takes it on its next start. The owner's words 2026-12-27 (infra-hq
  `effort-flag-in-agent-profile`).

## v1.25.0 — 2026-12-27

Minor: a content project's agent gets the owner's Chrome. The rubric is unchanged.

- Profile rule `content-chrome`: in a project with `kind = "content"` (`[_.vdx]` or the older `[vdx]`) the session
  starts with `--chrome`, Claude in Chrome: the sites it reads often refuse a script. The same class test as
  `content-without-code-plugins`. Checked with `vdx ai --dry-run` (vdx 0.86.0): t23b-content gets `--chrome`, a
  project of another class does not. A running session takes it on its next start. Asked by the owner 2026-12-25
  (t23b-content `content-chrome-profile-rule`).

## v1.24.0 — 2026-12-17

Minor: the HQ session's auto-compact window is 600K for Opus 5.5. The rubric is unchanged.

- Profile rule `hq-idle-compaction` adds `"modelSettings":{"claude-opus-5-5":{"autoCompactWindow":600000}}` to its
  `--settings`. Since Claude Code 2.1.334 "auto" compacts most 1M models near 400K; the HQs on m3 compacted at
  ~367k from 12-03, and idle compaction from 350k had the band 350-367k left. At 600K auto-compact comes near 567k.
  Per model, not the top-level `autoCompactWindow`: a new model in the HQ goes back to "auto", and then the window
  and the idle threshold are looked at again. Checked on Claude Code 2.1.337: `claude -p /autocompact` with the
  rule's settings says "600k tokens (from settings)" for Opus 5.5 (also `[1m]`), "auto" for Sonnet 5.5. A running
  HQ takes it on its next start. The owner's word 2026-12-17 (infra-hq `hq-compact-window`).
- The heading of v1.22.0, which the v1.23.0 entry replaced, is back.

## v1.23.0 — 2026-11-30

Minor: the class `content`, its profile rule, and Sentry by plugin on a WordPress site. `vdx init --kind content`
needs a vdx that bundles this set; the profile rule works on vdx 0.76 already, it reads `mise.toml` itself.

- `kinds.content` — texts and media of a site, code only for checks and export (t23b-content). `site` asks for a
  deploy of code, `sandbox` for nothing that reaches people; content reaches them. No targets yet, as with
  `sandbox`: the first audit of such a project names them.
- Profile rule `content-without-code-plugins`: in a project with `kind = "content"` (`[_.vdx]` or the older
  `[vdx]`) the session starts without typesafe, security-audit and six claude.ai account skills for office files
  (docx, pptx, xlsx, google-workspace, morning, import-memory; `skillOverrides`), about 1.7k tokens of every
  start. mattpocock-skills, global-auth and the claude.ai connectors stay — the owner's word 2026-11-30 (infra-hq
  `plugins-and-mcp-by-project-class`; vdx `plugins-by-project-class`).
- `observability` L2 and L3 take `wpackagist-plugin/wp-sentry-integration`. WordPress and its plugins log through
  PHP's `error_log`, not a library, and the plugin's own `sentry/sentry` lies in its folder outside git, where
  `anywhere` cannot see it. The evermind blog rises from L1 to L3, its target; a WordPress site without the plugin
  stays L1.

## v1.22.0 — 2026-11-29

Minor: `git.hooks` gets `nas-info-bats-scan`. The rubric is unchanged.

- `nas-info-bats-scan` — a `pre-commit` hook that runs nas-info's own `tests/bats-scan.sh --staged`: a bats line
  that cannot fail a test (`[ a ] && [ b ]`, `! cmd`, compound brackets) and an unbraced `$var` before a
  non-ASCII character in shell source do not get committed. 0 — commit, 1 — a hit with file and line, 2 — cannot
  scan, refused with the reason. A repository without that file passes in the shell, so there is no
  `when_exists` (nas-info `bats-scan`, the owner's word 2026-11-29: `smoke.bats` stood red three days unseen).

## v1.21.0 — 2026-11-28

Minor: classes of projects, the site standard, and `branch-protection` as the path to users (vdx
`new-project-standard`, the TZ's Р2–Р5, Р9; the owner's decisions DL #7–#9). Needs vdx 0.75: an older vdx
refuses the new predicates; it reads the set bundled with it. The profile is unchanged.

- `kinds`: `site` — the targets of a site, each the best level one site of the family already holds (a Grav
  site, vorobyev.org, www.vrbv.us on 2026-11-28); `sandbox` — nothing reaches users. The manifest names the
  class, `[_.vdx] kind`; a project's override still wins.
- `branch-protection` L3: every path to users waits for a check required of everyone. A Deployer recipe run by
  hand never counts; then one of: `kind = "sandbox"`, the hosting protects the branch, or CI deploys after the
  checks (`needs:`) and Vercel deploys nothing past them. Sites whose deploy waits for the tests rise from
  "unknown" to L4 (telegram.vorobyev.name, www.t23b.org, vorobyev.org, the Grav site).
- New axes, only with `kind = "site"`: `site-deploy` (recipe → smoke `/healthz` → rollback → deploy after the
  checks) and `site-share-card` (og:image with its size in a tracked template → served by the site itself →
  live 200 `image/png` 1200×630, by the manifest's `url`).
- `hint` on the levels that a new site meets first: what to do, which repository shows it, whom to write to.

## v1.20.1 — 2026-11-28

Patch: three predicates read live sites as they are (vdx `new-project-standard`, the TZ's Р6). The profile is
unchanged.

- `ci` L2–L4: the test pattern takes `composer -d <dir> test` and `composer --working-dir=<dir> test`. A site on a
  CMS keeps the CMS's own composer.json at its root and its tools in a folder; a Grav site ran its tests on every
  push and stood at L1.
- `static-analysis`, PHP: the flag `phpstan_present` is "an analyzer is there" and takes mago
  (`carthage-software/mago` or `mago.toml`) — a Tempest site checked with `mago analyse` stood at L0. The id stays.
- `observability` L3: `package_present` with `anywhere: true` — the Sentry SDK in any tracked composer.json or
  package.json outside `vendor/` and `node_modules/`, where a CMS plugin puts it. Needs vdx 0.73; an older vdx
  reads the root, as before.

## v1.20.0 — 2026-11-27

Minor: a new profile rule, `vercel-only-in-vercel-projects`. The rubric is unchanged.

- The vercel plugin, on in `~/.claude/settings.json` and near 15 KB of skills at every start, is off in a project
  with no `vercel.json`, `.vercel` or `apps/web/vercel.json` (`--settings` with `enabledPlugins`). vdx 0.69+ makes
  one `--settings` of it and `hq-idle-compaction`; an older vdx passes both, and Claude Code keeps only the last
  (vdx `hq-session-mode`, Sidetrack #6; infra-hq `vercel-plugin-by-project-class`, the owner's word 2026-11-25).

## v1.19.0 — 2026-11-22

Minor: `move.desk` and `move.shelf`, the places of `vdx take` and `vdx shelve`. The rubric is unchanged.

- `move.desk: /Volumes/Working/desk` — projects at work, by name and the owner's groups; `move.shelf:
  /Volumes/Working/repos` — every clone by `<host>/<path from the remote>`. vdx 0.68+ reads them: `vdx take`
  moves a project onto the desk and leaves a relative link on the shelf at its place, `vdx shelve` puts it back
  there and keeps its own work beside the clone, in `<place>.own/`. Older vdx passes the keys by (vdx
  `claude-memory-in-project`, DL #26–#28; nas-info `desk-and-shelf-take-shelve`).

## v1.18.0 — 2026-11-21

Minor: `git.hooks` gets `echelon-commit-wait`. The rubric is unchanged.

- `echelon-commit-wait` — a hook on `pre-commit-line`, the event git-guard's commit line runs before
  `git commit` (vdm-git 2.27+). echelon's wrapper `plugin/scripts/commit-wait-guard.sh` waits up to 60 s for
  the other machine's branch to arrive: 0 — commit, 3 — the line stops with the reason, a crash of echelon —
  a line and 0; `ECHELON_REF_GUARD=off` goes around it. `vdx doctor --fix` (vdx 0.58+) writes it into
  `~/.gitconfig` (vdx `vdx-push-waits`, DL #2; echelon `74f5cb1`).

## v1.17.0 — 2026-11-21

Minor: a new profile rule, `hq-idle-compaction`. The rubric is unchanged.

- The HQ session of an echelon consumer (`vdx ai --hq`) starts with `--settings` that turn on Claude Code's
  compaction while idle, from 350k tokens; every other session keeps it off, as `~/.claude/settings.json` says.
  The rule holds only in the HQ session (`session: hq`), which vdx reads since 0.67 (vdx `hq-session-mode`,
  DL #11).

## v1.16.1 — 2026-11-19

Patch: the description of `session.restore_all` says what it decides since vdx 0.59. The rubric is unchanged.

- Since vdx 0.59 `r` in the list and `vdx ai --restore` bring back every agent and cmux tab a fall took down,
  in any project; the key decides only whom the list names above it and when Enter is `r`. The comment said
  it decided whom `r` brings back (vdx `restore-after-any-crash`, Sidetrack #2).
- `metadata.version` of `vdx-environment.yaml` is the tag's again: v1.16.0 left it at 1.15.2.

## v1.16.0 — 2026-11-15

Minor: `agent.when[]` gets `obsidian-vault-chrome`. The rubric is unchanged.

- The Obsidian vault's agent starts with `--chrome`, so it can drive the owner's Chrome
  through the Claude in Chrome extension — price checks in his logged-in sessions, where
  shops refuse automation from a bare browser (REI answers 403). The predicate is
  `has_file wiki/vault-health.md`, the vault's governance hub; no other project matches.
  Chrome rather than the owner's default Firefox, because the extension exists for Chrome
  only. Asked by the owner 2026-11-15.
- Checked with `vdx ai --dry-run`: the vault — `matched: obsidian-vault-chrome`, `--chrome`
  in the command; `vdx` — nothing matched. Running vault sessions pick it up at
  `vdx ai --restart`.

## v1.15.2 — 2026-11-14

Patch: `session.always_list` leaves the profile. The rubric is unchanged.

- The key was set on 2026-11-05 for a while, until the choice of `vdx ai` was trusted: at a
  terminal every plain start showed the list, and a start that would go into a running
  session asked first. The owner, 2026-11-14: «мы сильно стабилизировали ситуацию —
  убираем этот рудимент». Without it the quiet cases are back: one agent of the project
  runs and no terminal at the seat shows it — attach; none runs and this machine's newest
  conversation is not finished — continue it; none at all — a new one.

## v1.15.1 — 2026-11-13

Patch: `echelon-ref-race` goes through echelon's wrapper. The rubric is unchanged.

- v1.15.0 called `bin/echelon guard ref` directly, so any failure of echelon itself — an edit
  synced half-way, a broken config — stopped every commit, branch and fetch on the machine.
  `plugin/scripts/ref-race-guard.sh` lets git pass with a line when echelon fails, stops the
  update only on its refusal, is bypassed with `ECHELON_REF_GUARD=off`, and starts Python
  only for `refs/heads/*`. Checked against a stand-in echelon: crash — git 0, refusal — 128,
  refusal with the bypass — 0, no echelon — 0, a tag alone — 0; the v1.15.0 command on a
  crash — 128.
- `vdx doctor --fix` rewrites the hook where v1.15.0 put it.

## v1.15.0 — 2026-11-13

Minor: `git.hooks` gets `echelon-ref-race`. The rubric is unchanged.

- `echelon-ref-race` — a `reference-transaction` hook: in `preparing` it asks
  `echelon guard ref` whether the other machine's branch has gone ahead and not arrived here,
  and refuses the update then. It catches what goes past a waiting commit line: a commit
  from a terminal, `merge`, `update-ref`. `vdx doctor --fix` writes it into `~/.gitconfig`.
- git appends the state to the command itself; a command that also passed `"$1"` would hand
  echelon two arguments, and its refusal (exit 2) in `preparing` would stop every ref update
  on the machine. The command names none.
- The other states, and a machine without echelon, exit in the shell: a transaction outside
  `preparing` starts no Python.

## v1.14.0 — 2026-11-11

Minor: `git.personal_hosts` gets the owner's ZeroTier zone, `*.zt.vorobyev.name`. The rubric is unchanged.

- `*.zt.vorobyev.name` — every host under the zone (vdx 0.54 reads `*.<domain>`): a project
  whose origin is the NAS there commits its Claude memory, and the NAS is not named in this
  public file. The public hosts under vorobyev.name stay out unless named, as `git.vorobyev.name` is.
- An older vdx reads the line as a host name nobody has: nothing changes there.

## v1.13.0 — 2026-11-05

Minor: the profile gets `session.machine_icons` and `session.always_list`. The rubric is unchanged.

- `session.machine_icons` — m3 🔹, lft 🟢: the mark of a machine on the list of `vdx ai`
  (vdx 0.51), the one the cmux sidebar shows for it.
- `session.always_list: true` — for a while, until the choice is trusted: at a terminal a
  start of `vdx ai` (0.51) goes into no session on its own; a plain start always shows the
  list, and a running session a start would go into is a question.
- An older vdx skips both keys.

## v1.12.0 — 2026-11-03

Minor: the profile gets `agent.hq_args`. The rubric is unchanged.

- `agent.hq_args` — `/echelon:whatsup`: the project's HQ session (`vdx ai --hq`, vdx
  0.49) opens a new conversation with the sheet; what comes from outside is its work.
  A conversation it continues gets no first prompt.
- A comment still said "mail session": it says "intercom session".
- An older vdx skips the key.

## v1.11.0 — 2026-11-01

Minor: the profile gets `session.restore_all`. The rubric is unchanged.

- `session.restore_all` — `has_file signals/sources.yaml`: in such a project (the
  HQ ones, which echelon feeds), a plain `vdx ai` (vdx 0.46) after the tmux server
  fell offers to bring back every agent it took down on the machine, of every
  project; elsewhere only the project's own. `vdx ai --restore` brings back every
  one wherever it runs.
- An older vdx skips the key.

## v1.10.0 — 2026-10-30

Minor: the profile gets `session.wrap_skills`. The rubric is unchanged.

- `session.wrap_skills` — `vdm:wrap`: in the one list of `vdx ai` (vdx 0.44), a
  conversation in which the skill ran and nothing was typed after it but the `!`
  commit line is `finished (wrap)`: Enter passes it by, and a plain start does not
  continue it without asking.
- An older vdx skips the key.

## v1.9.0 — 2026-10-27

Minor: the profile gets `move.after`. The rubric is unchanged.

- `move.after` — `echelon`: after `vdx move` (vdx 0.40) moves a project's folder,
  `echelon moved <old> <new>` rewrites the project's `path:` lines in echelon's
  `consumers.yaml` and `mcp.yaml`. The echelon checkout comes from the intercom
  directory (`intercom.sh role access-layer --path`), so the entry survives echelon
  moving too.
- An older vdx skips the key.

## v1.8.0 — 2026-10-23

Minor: the profile names where gitolite mirrors its repos, and a personal hook
guards Claude Code's memory. The rubric is unchanged.

- `personal_hosts` — `git.vorobyev.name` with `mirrors: [github.com/VoDmAl/{repo},
  github.com/FriendsOfVoDmAl/{repo}]`: vdx 0.38 counts a project personal only when
  nobody but the owner reads every place its commits reach — the host and each
  mirror (absent, or private with nobody else). `VoDmAl/ai-dev-plugins` is public,
  so cc-vdm-plugins keeps its memory out of git.
- `git.hooks` — `vdx-memory` (pre-commit): a commit that stages `.claude/memory/`
  calls `vdx doctor --staged`, which refuses it where somebody else reads, or when
  GitHub does not answer. vdx older than 0.38 refuses the flag — such a commit
  fails rather than passes.
- vdx 0.37 cannot read a host given as a mapping: use this set with vdx 0.38+.

## v1.7.0 — 2026-10-22

Minor: the profile gets `git.personal_hosts`. The rubric is unchanged.

- `personal_hosts: [git.vorobyev.name]` — repos there are the owner's alone, so
  vdx 0.37 puts Claude Code's memory of such a project under git with it and its
  path (`autoMemoryDirectory`) into `.claude/settings.json`. Any other repo gets
  the path in `.claude/settings.local.json` and the memory out of git
  (`.git/info/exclude`) unless the owner says yes; a project without origin
  counts as personal.
- An older vdx skips the key.

## v1.6.1 — 2026-10-22

Patch: one comment. The rubric's requirements and the profile are unchanged.

- `branch-protection`: the comment said L3 is unknown for every project, since
  nothing asks the hosting. vdx asks GitHub (since CLI 0.29), GitLab (0.33) and
  Bitbucket Server (0.34); another hosting stays unknown, with the reason.

## v1.6.0 — 2026-10-22

Minor: the profile gets `agent.intercom_args`. The rubric is unchanged.

- `intercom_args: ["/vdm:intercom check"]` — what the project's mail session
  (`vdx ai --intercom`, vdx 0.36) starts with: letters and wakes for the project
  go there, so the owner's own session stays quiet, and it ends itself with
  `vdx ai --close`. vdx puts these args right after the command: the channel
  flag takes a list of servers and would read a prompt after it as one more.
- An older vdx skips the key; a mail session it cannot start anyway.

## v1.5.0 — 2026-10-14

Minor: `observability` and `mock-infra` apply to an application only. The
profile is unchanged.

- Both axes take `applies_when: { not: *lib_intent }` — the condition of
  `release-artifact`, turned around. A logger, Sentry and a release in Sentry
  belong to a process that runs and fails with nobody watching; a mock server
  and the check that no mock reaches production belong to a service with
  dependencies. A library or a CLI reports to stderr and its exit code, and it
  had no way to meet these axes but an override.
- A library gets the axes `excluded`, out of the level count, as an app gets
  `release-artifact`. The calibration projects are applications and did not move.

## v1.4.2 — 2026-10-14

Patch: the vdx manifest moves to `[_.vdx]` of `mise.toml`. The profile is
unchanged but for a comment.

- `shared-infra` L3 and L4 read `shared_infra.precheck` and `shared_infra.provider`
  in `[_.vdx]` as well as in `[vdx]`. mise documents `[_]` as the table it never
  reads; `[vdx]` makes mise 2026.10 warn about an unknown field on every run.
  vdx 0.26 reads the manifest in `[_.vdx]`, and the older `[vdx]` too.
- README: the manifest example is `[_.vdx]`.

## v1.4.1 — 2026-10-13

Patch: config file names as the tools look for them. The profile is unchanged.

- `static-analysis` (node), flag `eslint_type_checked`: the pattern is
  `(recommended|strict)-?[Tt]ype-?[Cc]hecked`. A flat config names the
  typescript-eslint set `recommendedTypeChecked` or `strictTypeChecked`, and the
  flag looked for `recommended-type-checked` from `.eslintrc`: it missed every
  flat config unless the name stood in a comment.
- ESLint flat config: `eslint.config.js`, `.mjs`, `.cjs`, `.ts`, `.mts`, `.cts`
  — the list ESLint 10 looks for (`lib/config/config-loader.js`). One YAML
  anchor for `static-analysis` and `code-style`; `code-style` L2 and L4 knew
  only `eslint.config.js`.
- `code-style` formatter: every config file Prettier 3.9 looks for (`.prettierrc`
  and its `.json`, `.yaml`, `.yml`, `.json5`, `.toml`, `.js`, `.mjs`, `.cjs`,
  `.ts`, `.mts`, `.cts` forms, `prettier.config.*`), the `prettier` key in
  `package.json`, `biome.json` and `biome.jsonc`. Before: `.prettierrc` and
  `biome.json`.
- On 2026-10-13 the levels of telegram.vorobyev.name, www.t23b.org and
  trading-tools-bookmap did not move; vdx's `static-analysis` went from L3 to L4.

## v1.4.0 — 2026-10-13

Minor: a library is not asked to start. The profile is unchanged.

- `lifecycle-interface` L3 asks `up` and `down` only of an application. A
  project that declares it publishes an artifact (lib-intent, the condition of
  `release-artifact`) reaches L3 with `build`, `test`, `check` and `fix`: a
  library is released, not started, and a `down` for it would be invented for
  the predicate. L2 is unchanged.
- lib-intent has one definition in the set: a YAML anchor in
  `lifecycle-interface` L3, and `release-artifact.applies_when` refers to it.
  The condition is the same as before.
- A meta repo whose root has no stack manifest of its own reads lib-intent
  from its `primary_subpackage` with vdx 0.25. An older vdx reads only the
  root, and such a repo is still asked for `up` and `down`.
- On 2026-10-13 the levels of telegram.vorobyev.name, www.t23b.org and
  trading-tools-bookmap did not move: all three are applications.

## v1.3.0 — 2026-10-08

Minor: what to do when a session cannot read the guarded folders. The rubric
is unchanged.

- `vdx-environment.yaml`: `session.folders_fix` — vdx 0.24 checks before a
  start or an attach whether the session can read `~/Downloads`, `~/Desktop`
  and `~/Documents` (through the tmux server, whose rights its sessions have)
  and, when it cannot, prints one warning and this fix: nas-info's run in a
  plain terminal. An older vdx ignores the key.

## v1.2.0 — 2026-10-08

Minor: the echelon channel flag for every echelon consumer, and none for a
focused session. The rubric is unchanged.

- `vdx-environment.yaml`: the `echelon-channel` rule matches a project with
  `signals/sources.yaml` (`has_file`) instead of one with `mail.watch`.
  echelon now sends every consumer "the project's slice is complete" over the
  channel, not only mail; without the flag Claude Code drops the event. On
  2026-10-08 the file is in all seven projects of echelon's `consumers.yaml`
  and in no other. New with the flag: telegram.vorobyev.name, www.t23b.org,
  global-auth-risk-model — their running sessions are reported as running
  without it until `vdx ai --restart`.
- `vdx-environment.yaml`: `echelon-channel` is marked `wakes: true` — vdx 0.23
  leaves it out for `vdx ai --focused`, a session nothing wakes. An older vdx
  ignores the key.

## v1.1.0 — 2026-10-08

Minor: a second personal hook. The rubric is unchanged.

- `vdx-environment.yaml`: `git.hooks` gets `echelon-guard` — echelon's guard
  on pre-commit, without arguments: it asks echelon whose repository it runs
  in (echelon, a consumer with its `guard.allow`, or neither — then it
  passes). Applies where the echelon clone is (`when_exists`).
  `vdx doctor --fix` writes it into `~/.gitconfig`. A repository that still
  calls the guard from its own `pre-commit` runs it twice until echelon drops
  that line.

## v1.0.0 — 2026-10-07

Major: the rubric is schema 0.3, and three axes measure what they name. Needs
vdx 0.22; an older vdx would score the new axes as L0 without a word, and vdx
0.22 refuses a schema newer than it reads.

- `ci` is the signal, read from GitHub Actions: L2 — tests run on every push
  to main/master and their failure is not masked (`|| true`,
  `continue-on-error`); a PR-only trigger does not count. L3 — CI calls the
  project's `check` and `test` tasks (or their `name:*` forms) through its
  runner. L4 — the checking job runs across a matrix, or everything CI ships
  waits for it via `needs:`. Above L1 other CI systems are "unknown". Sentry
  release and the `deploy` check name left L4 (Sentry release stays in
  `observability`).
- New critical axis `branch-protection`: main takes changes only after a
  required check. Only the hosting knows, and vdx has no hosting extension yet,
  so L3 is "unknown" for everyone; below L3 the axis asks nothing
  (`not_required`) and does not hold the overall level down.
- `git-hygiene`: L2 — the repository installs its hooks itself on a normal
  install (husky in `prepare`/`postinstall`, only `postinstall` under Yarn 2+;
  the lefthook and simple-git-hooks packages; `cghooks add` in
  `post-install-cmd`; `git config core.hooksPath` in an install step or the
  `up` task). L3 — pre-commit or pre-push calls a vocabulary task. L4 —
  pre-push calls every vocabulary task CI calls. `commit-msg`, `post-commit`,
  `post-merge` left the ladder. Whether the hooks are on in a clone is a note
  next to the axis (`clone_check: git-hooks`), not a level.
- Removed predicates, refused in a schema 0.3 set: `gh_workflow_blocks_pr`,
  `git_hook_installed`, `command_succeeds`.
- Levels L3 and L4 reworded to match.
- `vdx-environment.yaml`: `git.hooks` — personal hooks in git's user config
  (Git 2.54); the first is `vdm-crystal`, vdm's crystal gate on pre-commit.
  `vdx doctor` checks them, `vdx doctor --fix` writes them. Older vdx ignores
  the key.
- Calibration (2026-10-07): overall levels unchanged — vdx L1, telegram L2,
  t23b L1, bookmap L1, cc-vdm-plugins L0. Axis moves: vdx `ci` L4 → L2,
  telegram `ci` L2 → L4, bookmap `ci` L2 → L1 with L2 unknown (its tests are
  in GitLab CI and masked), limeflow `git-hygiene` L2 → L1.

## v0.7.0 — 2026-10-07

Minor: `vdx-environment.yaml` names the machines a project's agent runs on.

- `session.machines`: `lft`, `m3`. Before a start `vdx ai` asks the other one
  over ssh which Claude Code sessions run there and in which directories. A
  conversation started there before vdx named machines is now seen as that
  machine's and continued there, and a new conversation (`--new`, a project
  with none yet) while an agent of the project runs on the other machine
  starts only after a yes. Needs vdx 0.21; older vdx ignores the key.
- `vdx-rubric.yaml`: `metadata.version` `"0.6.0"` → `"0.7.0"` to match the tag;
  axes, levels and predicates are unchanged, so audit results do not move.

## v0.6.0 — 2026-09-30

Minor: `vdx-environment.yaml` says where the repos with authors live.

- `git.author_pool`: `~/AI Projects`, `~/PhpstormProjects`,
  `~/PhpstormProjects/git.vorobyev.name`. In a repo without its own commit
  author `vdx ai` proposes one from the authors of the repos there — by this
  repo's history, the same remote group and similar names — and Enter writes
  the first into `.git/config`; `vdx doctor` names it. Needs vdx 0.15; older
  vdx ignores the key.
- `vdx-rubric.yaml`: `metadata.version` `"0.5.0"` → `"0.6.0"` to match the tag;
  axes, levels and predicates are unchanged, so audit results do not move.

## v0.5.0 — 2026-09-30

Minor: `vdx-environment.yaml` names the project in the session.

- `session.project_names`: after `[vdx] name` in a project's `mise.toml`, the
  session's `{project}` is the first name the intercom directory of the vdm
  plugin keeps for the repo (`~/.claude/vdm/intercom/_registry/{repo}.json`,
  `names.0`) — `vodmalbot@lft` rather than `telegram_vorobyev_name@lft`.
  Without either, the repo name as before. Needs vdx 0.14; older vdx ignores
  the key.
- `vdx-rubric.yaml`: `metadata.version` `"0.4.0"` → `"0.5.0"` to match the tag;
  axes, levels and predicates are unchanged, so audit results do not move.

## v0.4.0 — 2026-09-28

Minor: the set gains a second document, `vdx-environment.yaml`.

- **New document** [vdx-environment.yaml](vdx-environment.yaml): the
  person-and-machine half of the set, read by `vdx ai` to start an agent in a
  project. `vdx-rubric.yaml` stays the project half; one tag versions both.
  - `agent`: `claude --dangerously-skip-permissions`, resumed with `--continue`.
  - `agent.when[echelon-channel]`: a project whose `signals/sources.yaml`
    declares `mail.watch` also gets
    `--dangerously-load-development-channels plugin:echelon@echelon`, and the
    confirmation dialog that flag causes on every start is answered with Enter.
  - `session`: tmux, named `{project}@{host}`.
- Never bundled into vdx: it is found through `$VDX_ENVIRONMENT` or a
  `~/.vdx-environment.yaml` symlink. Format:
  [environment-format.md](https://github.com/VoDmAl/vdx/blob/main/docs/specs/environment-format.md).
- `vdx-rubric.yaml`: `metadata.version` `"0.3.1"` → `"0.4.0"` to match the tag;
  axes, levels and predicates are unchanged, so audit results do not move.

## v0.3.1 — 2026-05-24

Patch: `applies_when` predicate on `release-artifact` (O35 close).

- New optional axis field `applies_when: <Predicate>`. When set and the
  predicate evaluates to `false` against `evalCtx`, the axis is marked
  `drift_kind: excluded` and doesn't count toward overall scoring — same
  semantics as `applies_to`-non-match. Evaluated *after* `applies_to` so
  the stack filter still gates first.
- `release-artifact` is now gated by `applies_when`: any of
  - **Node lib signal**: `package.json` exists AND `private != true` AND
    at least one of `publishConfig`/`bin`/`main`/`exports`/`module` is
    present.
  - **PHP lib signal**: `composer.json` exists AND `name` is present AND
    `type != "project"`.
  Applications (`private: true` for Node, `type: project` for PHP) get
  `excluded` instead of a noisy L1-L2 reading.
- `metadata.version` bumped: `"0.3.0"` → `"0.3.1"`.

Effect on the calibration projects (vs v0.3.0):

| project | release-artifact before | release-artifact after | overall |
|---------|:---:|:---:|:---:|
| telegram (PHP app, `type: project`) | L1 | **excluded** | L1 → L2 (restored) |
| t23b (PHP app, `type: project`)    | L1 | **excluded** | L1 (unchanged) |
| bookmap (Node app, `private: true`) | L1 | **excluded** | L1 (unchanged) |
| vdx-cli (Node lib, `private: false`, `bin`+`publishConfig`) | L4 | **L4** | L1 (unchanged) |

Telegram is restored to L2 — the false-positive from v0.3.0 is closed.

## v0.3.0 — 2026-05-24

Minor: new axis `release-artifact` (O34 close).

- **New axis** `release-artifact` (class: `supporting`,
  `applies_to: [node, php, ruby, python]`). Measures publish-readiness as
  metadata completeness + entry points + registry signals:
  - **L1**: required fields present (`name` + `version` + `license` for
    npm; `name` + `license` for composer).
  - **L2**: + `description` + `repository` + LICENSE file (npm) or
    + `description` + LICENSE file (composer).
  - **L3**: + `files` whitelist + entry point (`bin` / `main` / `exports`)
    for npm; or `autoload` + `type` for composer.
  - **L4**: + `publishConfig` + `homepage` + `bugs` (npm); or
    `extra.publish` (composer).
- `metadata.version` bumped: `"0.2.2"` → `"0.3.0"`.

Known design limitation: the axis applies broadly to all node/php/ruby/python
projects, including non-library apps that have no publish lifecycle. This
produces a fair-but-noisy signal for apps — they score L1-L2 instead of
being excluded. Suppress via `.vdx-overrides.yml` if the project is not
meant to be published. A future refinement (O35) will add an
`applies_when` predicate so the axis self-skips for apps.

Effect on the calibration projects (after this rubric upgrade):

| project | overall before v0.3.0 | overall after v0.3.0 |
|---------|:---:|:---:|
| telegram (PHP app) | L2 | L1 (release-artifact L1 — no publish metadata) |
| t23b (PHP app)    | L1 | L1 (unchanged) |
| bookmap (Node app) | L1 | L1 (unchanged) |
| vdx (meta + cli)  | L1 | L1 (release-artifact **L4** on cli/) |

Telegram dropped because the new axis honestly reports that a PHP
application is not a publishable artifact. This is a calibration signal,
not a bug — see O35 for the proper fix.

## v0.2.2 — 2026-05-23

Minor: `applies_to` filter for stack-specific axes (partial close of O30).

- New optional axis field `applies_to: [<stack-id>, ...]`. When set and
  `ctx.stack` is not in the list, the axis is marked
  `drift_kind: excluded` and doesn't count toward overall scoring. Does
  not change any existing predicate.
- Five axes are tagged `applies_to: [php, node, go, python]`:
  - **critical**: `tests`, `static-analysis`
  - **supporting**: `code-style`, `dependency-hygiene`, `mock-infra`
- Not tagged (universal): `lifecycle-interface`, `ci`, `reproducibility`,
  `secrets-config`, `git-hygiene`, `observability`, `docs`, `shared-infra`,
  `shared-infra-drift`.
- `metadata.version` aligned with the tag: `"0.2.0"` → `"0.2.2"`.

Effect: meta projects (documentation + a nested CLI such as vdx itself)
no longer get a false L0 on critical stack-specific axes; they are now
`excluded` and the overall computation ignores them under D7
`weighted_two_class`. Stack projects (php/node/go/python) are unchanged.

## v0.2.1 — 2026-05-23

Bugfix release after the Step D tuning of the native evaluator.

- `mock-infra` L3 regex: `mock[-_]?(server|api|service)` →
  `mock[-_]?[a-zA-Z0-9_-]*(server|api|service)`. Now matches services
  like `mock-bookmap-api`, `mock-stripe-server`, etc.
- `static-analysis.php.flags.phpstan_present`: widened to an `any_of`
  with a fallback on the presence of `phpstan.neon` /
  `phpstan.neon.dist` / `phpstan.dist.neon`. Previously, projects with
  PHPStan only in CI (no composer dependency) scored 0 on this flag.

Calibration on reference projects (after the fix):

| project | overall | reproducibility | static-analysis |
|---------|:-------:|:---------------:|:---------------:|
| telegram (PHP) | L2 | L2 | L4 |
| t23b (PHP) | L1 | L2 | L1 |
| bookmap (Node) | L1 | L2 | L1 |

## v0.2.0 — 2026-05-23

Initial publish.

- 14 axes: 4 critical (`lifecycle-interface`, `tests`, `static-analysis`,
  `ci`) + 10 supporting (`reproducibility`, `code-style`,
  `dependency-hygiene`, `secrets-config`, `git-hygiene`, `observability`,
  `docs`, `mock-infra`, `shared-infra`, `shared-infra-drift`).
- Scoring: weighted two-class (D7), `supporting_threshold: 0.8`.
- Stack implementations for PHP and Node/TS (the `static-analysis` axis
  uses `storage: flags`, the D2 refinement for orthogonal TS flags).
- Level semantics — delta-style: `levels.LN.requires` describes only the
  delta against L(N−1); the axis level is the longest continuous run.
- Calibration on reference projects (telegram / t23b / bookmap): all
  capped at L2 due to the `ci` axis (no real PR gating).
