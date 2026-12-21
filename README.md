# Skills

Personal agent skills.

`implement` builds an authorized feature, fix, or handoff with minimal, maintainable code and verified behavior. It uses the installed `codebase-design` skill for design decisions, `tdd` to build test-first, and `effect` with `effect-design` for Effect v4 work; it does not introduce Effect into other projects. `improve` is a fresh-eyes second pass after implementation: it re-solves the problem, cuts what the solution doesn't need, proposes cuts that change agreed behavior, runs the `effect` cold review on Effect diffs, and hints at `audit-effect` for Effect mismatches that recur beyond the change. `build` runs both in one go: `implement`, then `improve`; on an issue (`/build 12`, or an issue branch) it then commits, pushes, opens a PR that closes the issue and sets its Status to In Review; after that it leaves review, the bot's fixes and the merge to the review bot. It reads them as sibling files, so install all three together.

`subagents` lists the models a subagent can run on and what each suits. `implement`, `improve` and `examine-work` point to it, so install it with them.

`effect` and `effect-design` live in `konzeptlab/factory`: install them from there with `npx skills add konzeptlab/factory -g --skill effect --skill effect-design`.

`digest` is user-invoked: send `/digest` in a conversation that got noisy, and the agent rewrites it down to the critical information. It picks the one thing you need to decide, do or understand, drops every fact you'd decide nothing differently without, and shows the rest as a picture, code or steps with a short title. In T3 it renders flows and diffs from `template.html`, and explains new things as a click-through with one concrete case from `walk.html`. It keeps that standard for the rest of the conversation. `examples.md` holds before/after pairs. Every skill that reports to you points to it: the skill names what goes in, digest how it reads. Install it with any of them.

`refactor` simplifies the code under discussion while preserving observable behavior through small, verified changes.

Install all:

```bash
npx skills add pauljasperdev/skills -g --agent claude-code codex --skill '*' -y
```

Install one:

```bash
npx skills add pauljasperdev/skills -g --agent claude-code --skill to-thread to-worktree-thread issue2thread issue2claude
```

The `gemhog-*` skills are the Gemhog content pipeline; Notion holds the content (backlog, Reports, Skripte), the skills hold the rules. The backlog is a kanban board (Ideen, Up Next, Researched, Skript, Voiceover, Ready to post, Queued): a status names what an idea has, and each skill, called without a topic, takes every idea in the column before its own and moves it on. `gemhog-content` is the shared reference the others read by relative path (channel, formats, source and number rules, where things live in Notion), so it is always installed with them. `gemhog-research` turns a named backlog idea, or with no topic every idea in Up Next, into its Report and stops there; each idea gets a researcher subagent and an independent reviewer subagent, and only the main session writes to Notion. `gemhog-script` derives up to three Videoansätze from a Report, waits for the choice, then writes the Skript and its ElevenLabs-Fassung. `gemhog-voiceover` has Eleven v4 speak that Fassung in Paul's cloned voice through the ElevenLabs connector and saves it as the one `voiceover.mp3` in the short's folder; every run spends credits, so it generates on order only. `gemhog-publish` uploads an exported short to the content bucket and adds it to the Buffer queue of the Gemhog YouTube, TikTok and Instagram channels, with texts built from the Videobeschreibung; it shows Paul the texts before anything is queued. Install them together, per workspace: `npx skills add pauljasperdev/skills --agent claude-code codex --skill gemhog-content gemhog-research gemhog-script gemhog-voiceover gemhog-edit-short gemhog-publish -y`.

`gemhog-edit-short` edits a Gemhog short in HyperFrames: the speaker is on screen for the hook take, then a voiceover file runs over graphic scenes in the gemhog.com look, with word-by-word captions, quiet sound effects and a closing card. One script (`scripts/short.py`, run with `uv`) finds the cut points from the waveforms, assembles the project, follows clips trimmed in Studio and checks the export. It expects the workspace to hold `media/sound/` (pop and swoosh) and logos in `media/`.

`audit-effect` is manually invoked to audit Effect usage across the current codebase and produce pattern-level findings with standalone refactoring prompts. It searches for the `effect` Patterns shapes and breaches of the `effect-design` rules, and uses `codebase-design` for architecture judgment; the audit leaves code unchanged.

`to-thread` opens a new native T3 thread on the current branch and worktree, keeping uncommitted files available and skipping setup.

`to-worktree-thread` opens a new native T3 thread with a new branch-backed worktree and automatic setup. It uses the shared T3 adapter from `to-thread`. Both accept a supplied model and optional provider/options, and ask when no model is supplied.

`issue2thread` uses `to-worktree-thread` with issue selection, blocker gating, examination prompts, Status updates, and issue links on the new threads. `issue2claude` and `issue2codex` select default profiles owned by `issue2thread`; an explicit user model, provider, or option overrides those defaults through the adapter CLI. Install both dispatch skills alongside the issue skills.

`examine-work` investigates prompts or supplied briefs read-only without requiring a tracker. Its report, written per `digest`, is a discussion basis: the proposal against today in a diagram or code, the decisions with a recommendation each, the defaults it takes, and the gaps that keep it incomplete. Use it standalone, for example: `$examine-work investigate adding CSV export to the current dashboard`. It designs with `codebase-design` and, for Effect code, `effect-design` from `konzeptlab/factory`.

`miro-spec` and `miro-tickets` take an idea to GitHub issues with one Miro board per spec. The chat is where the spec owner reviews and decides; the Miro board is what will be built, and an item goes onto it only after the owner's ok in chat. `/miro-spec` digs facts silently with subagents, then shows one thing at a time: scope (where we are, where we go, in and out), behaviour (rules, one example and one failure each, screens in five states), one architecture diagram with options when a real choice exists, the services and table changes, and one interface per service, reviewed with `codebase-design` (and `effect-design` for Effect code); a fresh reviewer that never saw the chat does the final check. After each write it says exactly what it added, and at the start of a session it shows what others changed on the board. Questions and decisions go to a log under `~/.miro-spec/<board>/`, not onto the board. `BOARD.md` holds the frames, diagram rules, the stop rule and the verified Miro mechanics, `GRILL.md` how every message reads and what to ask per step; `scripts/mapparse.py` checks a diagram's read-back and renders it to PNG. `/miro-tickets <board>` reads only the Miro board, checks it against the code, shows the slices in chat (slice 1 the thinnest working path with the shared types and migrations) and files self-contained issues with the files each may touch; when the board isn't ready it lists the gaps and hands back to `/miro-spec`, and after the build it compares the merged code with the board. Both need the Miro MCP connector and `subagents`; `miro-spec` also `codebase-design`, `effect-design` and `digest` (its template draws the chat pictures), `miro-tickets` also `issue2thread`; install them together.

`miro-build <board>` builds a ticketed spec: it opens one T3 worktree thread per ready, unblocked issue of the spec, each starting with `/build <N>`, so it skips the examination `issue2thread` starts with; the spec already settled the design. Issues that need a human, wait on a blocker or wait on a question are listed, not sent. Rerun it after merges for the next wave; when every issue is merged it hands over to `/miro-tickets` for the after-build check. It needs `to-thread`, `to-worktree-thread`, `build` and `issue2thread` (for the issue tracking rules); `issue2thread` itself stays unchanged.

`miro-roadmap` grills the people who decide into a Now / Next / Later technical roadmap on one Miro board. Subagents first gather today's facts from the repo and tracker (hotspots, tech debt, open work, constraints); each candidate is then grilled as an outcome with its theme, value, effort and dependencies, drawn on a value-vs-effort matrix, and placed in a lane within a 70 / 20 / 10 capacity split. Once the owner agrees, `/miro-roadmap <board>` updates it, logging each change with its reason and trade-off. `BOARD.md` holds the board template and the Miro mechanics; `METHODS.md` is the method text from Anthropic's `roadmap-update` skill, Apache-2.0 (`LICENSE-METHODS`), without Gantt, RICE and ICE. It needs the Miro MCP connector and the installed `grilling` skill; it stands alone from `miro-spec`.

`examine-issue` wraps `examine-work` with issue retrieval, milestone context, a Status change to In Progress, and a link from the issue to its T3 thread before repository investigation. Install both together (`--skill examine-issue examine-work`), including when using the issue dispatchers. Explicit read-only invocations skip the change; dispatched examinations leave Status changes to the dispatcher.

Issue tracking is GitHub Issues in each repository's `origin`, used through `gh` 2.94 or newer:

- Status and Priority are single-select fields of the konzeptlab organization Project `Issues`; skills resolve field and option IDs by name.
- Status runs Triage, Backlog, Todo, In Progress, In Review, Done, Canceled. Triage is the inbox: an issue an agent files goes in with Status Triage, an issue with no Status counts as Triage, and only Paul moves an issue out of it.
- Starting work sets Status to In Progress. The dispatch queue is open issues with Status Todo, ordered by priority (Urgent, High, Medium, Low, none), then age.
- An issue is blocked while any of its blocked-by issues is open.
- The milestone is the repository milestone; branches are `<prefix>/<N>-<slug>`, using T3's branch name prefix setting (`t3code` when unset).
