---
name: miro-tickets
description: Cut a Miro spec board that is Ready for tickets into self-contained GitHub issues once the spec owner approves the cut in chat; after the build, compare the merged code with the board.
disable-model-invocation: true
---

# Miro Tickets

The Miro board is what will be built; an issue is one slice of it, built AFK by a fresh agent from the issue and the repo alone. Your only spec source is the Miro board: no log, no scratch files, no earlier chat. The spec owner approves the cut in chat before anything reaches GitHub; design happens only in `/miro-spec`.

- The contract (frames, diagrams, reads, writes) → [`../miro-spec/BOARD.md`](../miro-spec/BOARD.md)
- Every message in [`../miro-spec/GRILL.md`](../miro-spec/GRILL.md)'s Message form; "Miro board", never bare "board"

**After a compaction**: re-read this file and BOARD.md; say in one line which step you are in before the next action.

## 1. Gate

- Miro board link from the user; none → ask
- Board status `Ticketed` → **Ticketed mode** (below)
- Board status `Ready for tickets` and all hold: every Behaviour example traces to an interface or a table; every new or changed service on the Services frame has an interface; every table change has its steps; the header names the repo
- Fails → the gaps in chat, one line each (frame, what is missing); end with "run `/miro-spec <board>`"; no drafts, no design here
- Done: passed, Ticketed mode, or ended with the gaps

## 2. Read

- Full read per BOARD.md (Read): text, code verbatim, picture twins, the Architecture diagram through mapparse
- Index: each example (E ID, story, rule, failure), each service with its interface and dependencies, each table change with its steps, Terms, Out
- Done: nothing on the Miro board unread; every E, service and table change indexed

## 3. Check against the code

- One read-only subagent (`$subagents`); brief: the indexed board, the repo root. Returns with `path:line`: the code that owns each service or table today and the pattern to follow; the files each slice will touch; what must move first so a slice lands small; every consumer of each changed interface or table; anything the board misses or contradicts
- A contradiction or a missing decision → step 1's Fails path
- Done: every service and table change has its files

## 4. Cut

- **One slice = one small PR**: one change, said in one sentence, reviewed in one sitting, tested alone. Tables, a service, its callers and its screen are usually separate slices
- **Merges alone**: main stays shippable after every slice; unfinished work stays hidden the way the repo's `AGENTS.md` says, else backend first and the entry point (route, button, menu item) last
- **Shared types and tables** come with the first slice that uses them; blockers only where a slice needs another's code; prefer a wide frontier
- **Breaking table change**: add new → move readers (one slice per group of readers) → remove old (blocked by every move)
- **Human needed**: a slice that needs a person (an account, a secret, a manual run, a review) is marked with who and what
- **Coverage**: every E in exactly one slice; every interface and table change introduced by exactly one slice
- In chat: one table (slice · what the user notices, or "hidden" · blocked by · examples · human needed), the order, the critical path
- Done: the spec owner's ok on slices, order and blockers

## 5. Write

One file per issue, the body exactly as filed:

````markdown
Spec: [<board title>](<board link>), for context only; this issue is complete.
Needs a human: <who, what> ← only when marked

## What changes

<1–3 lines, from the user's or operator's side>

## Behaviour

- [ ] E3 <rule>: <example>. If <X>, then <Y>. Tested at <service or screen>

## Interface

```ts
<copied verbatim from the Interfaces frame: what this slice builds, then what it uses>
```

Shared: <each name above another slice uses> → <that slice's issue title>
Data: <table change and its step, from the Data frame>
Names: <UI word> = `<CodeName>`, from Terms

## Likely files

- `<path>`: <why>

A hint: change whatever the goal needs. A missing decision only the spec owner can make → comment the question here naming them, end your run.

## Out of scope

- <Out cards a builder of this slice would reach for>
- <neighbouring slice>: <its issue title>
````

- Self-contained: copy the board slice once; the builder never needs to open the Miro board
- Every interface name and type from the board verbatim; inside each service the builder chooses
- Title: the outcome in domain words, ≤12 words; body ≤ ~800 words plus code; over → split the slice
- Two or more slices → one more file, the **overview issue**: the parent of every slice, never built, so an agent on the Miro board or on any one issue finds the rest. Title: `<board title>: overview of all issues`. Body, as in:

````markdown
The whole of <board title>, on one page. Nothing is built in this issue; its sub-issues are the complete work.

**Goal:** <the header's goal>
**What gets built:** [Miro board](<board link>)

## How the parts fit together

- <part, in domain words>: <slice> → <slice>, after <slice>

What an issue waits for is its "blocked by"; where this page differs, the issue is right.

## For agents

- Build only your own issue; it is complete. Look here for what comes before, after and beside it.
- Work that belongs to another sub-issue stays there.
````

- The overview names every slice once, by title in the draft, by `#<N>` once step 7 files it; titles and progress GitHub then shows in its sub-issue list. Its first line never starts with `Spec:`, the mark `/miro-build` finds slices by
- Done: one body per approved slice, plus the overview; coverage unchanged

## 6. Cold read

- A fresh subagent with the slice drafts and read access to the repo, nothing else. Returns every question it would ask before building, every example no test can check, every open choice, every file it would need that Likely files leaves out, every Interface name another draft uses that Shared leaves out
- Fill from the Miro board; a missing decision → step 1's Fails path
- Done: comes back clean

## 7. Publish

- In chat: a link to each body file and what changed since the approved cut; ok → publish
- Repo from the header; tracker conventions from its `AGENTS.md` / `CLAUDE.md`. In this order:
  1. The overview issue (none for a single slice): `gh issue create -R <owner>/<repo> --title … --body-file <file> [--parent <N>] [--milestone <name>]`, its parent only one the user or the repo names
  2. The slices one at a time, blockers first: the same command with `--parent <overview>` and `--blocked-by <N,…>`; human-needed issues get the repo's label for that, if one exists
  3. `gh issue edit <overview> --body-file <file> --add-blocked-by <every slice>`: slice titles in the body now `#<N>`; while blocked, no dispatcher picks it up
- Re-read each issue: body, `blockedBy`, parent; the overview: every slice in its `subIssues` and in its body
- Miro board, one write: header Issues link → the overview issue (a single slice: that issue), board status `Ticketed`; no issue content on the board
- Last message: the overview's link; per issue link, blockers; the frontier ready to dispatch; end: "next: `/miro-build <board>`"
- Done: every issue verified; the header links the overview; board status Ticketed

## Ticketed mode

Both checks, per slice issue: open → the first, closed → the second.

- **Board changed since**: an open issue whose copied slice differs from the board → the edited body shown in chat; ok → edit it and comment what changed; it has a thread or an open PR → comment only
- **After the build**: one read-only subagent compares the merged code with each frame: every E tested, every interface as on the board, every table change in its migrations, nothing outside the board. Gaps → new slices, shown in chat as in step 4, filed as in step 7 under the existing overview; code that should change the board instead → before → after in chat; ok → update that frame per BOARD.md, append its D row to the log folder's log.md, refresh snapshot.json, then one line naming exactly what changed
- **Overview**: slices added, dropped or reordered → its body and `blockedBy` follow; every slice closed and no gap left → close it
- Done: every gap is a filed issue or an approved board change; the overview matches its sub-issues
