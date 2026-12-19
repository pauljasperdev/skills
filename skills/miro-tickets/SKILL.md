---
name: miro-tickets
description: Turn a Miro spec board that passed its readiness check into GitHub issues, one vertical slice each, that agents build AFK until pre-merge.
disable-model-invocation: true
---

# Miro Tickets

The Miro board is the spec; an issue is one slice of it, and issues live only in GitHub. A fresh agent builds each issue **AFK** from the issue and the repo alone; nobody reads it again until pre-merge. Bar: a builder of any issue has nothing left to ask. Your only source is the Miro board: no log, no scratch files, no earlier chat.

**After a context compaction**: re-read this file and [`../miro-spec/BOARD.md`](../miro-spec/BOARD.md) (the contract: frames, IDs, tables, stop rule, reads, writes); say in one line which step you are in before the next action.

"Board status" is the Miro header field; "Project Status" the GitHub Project field. Always "Miro board" or "GitHub Project", never bare "board".

## Provenance

- Every issue line traces to a Miro board frame
- The user's messages here shape only slicing: boundaries, titles, blocked-by edges
- Slicing is your proposal until the user approves it
- A missing decision or design goes to the Miro board's Open; this skill files what the Miro board decided and nothing more: no design, no grilling, no drafts past a failed check

## 1. Check

- Miro board link from the user; none → ask
- Board status **Ready for tickets**, re-check only: Open clear (BOARD.md); no unresolved comments; header names the repo and the parent or `none`; the picked shape is a human's Decided row; every new or changed Change map arrow carries I-IDs and the Interfaces frame holds them; every E has a seam
- Board status **Ticketed** → **update mode**, steps 2–8 on the delta: the parent's or milestone's issues (`gh issue list`) and their Builds lines; S/E/I/C IDs no issue builds → new issues; a `Replaces:` row whose replaced row an issue builds → edit that body + comment what changed; that issue in Project Status In Progress → comment only, tell the user
- Fails → each gap as an Open row on the Miro board (frame, what is missing, owner: the header person who decides that kind), board status Drafting; tell the user the gaps and end with "run `/miro-spec <board>`"
- Done: check passed, update mode set, or gaps on Open and the run ended

## 2. Read

- Full read per BOARD.md (Writes and reads): text, code, picture twins; each map through `python3 -I <miro-spec skill folder>/scripts/mapparse.py`
- Index by ID: each story, each E (Title, story or stage, seam), each module, interface item and data change (owning module), Terms with Code names, Out of scope, Stages
- Done: nothing on the Miro board unread; every S, E, M, I, C indexed

## 3. Slice

- **Tracer bullets**: each issue a thin end-to-end path through every module it needs, one fresh session
- Feature: a path along changed Change map elements, screen to store. Infra: a stage's path, trigger to what runs after it (Deployment). New area → the first is the thinnest, real interfaces wired
- **Verifiable alone**: each criterion's Given is reachable from the issue plus its blockers; each code change has a criterion that observes it; never a test-only or interface-only issue
- **Blocker edges**: each follows a Change map arrow from the blocked issue's elements into one the blocker creates or changes, or the shared-interface rule: a shared interface is built by the first slice that uses it end to end. Not an edge: release order; a shared small error or type (whichever lands first adds it). Prefer a wide frontier
- A `moves` arrow → a prefactor issue, blocking the slices whose path crosses the moved code
- Coverage per ID: every E in exactly one issue's criteria; every S reached through its examples; every I and C introduced by exactly one issue (expand–contract may touch them again)
- Done: draft breakdown + coverage table by ID, no gaps, no doubles; the critical path named

## 4. Check against the code

- One read-only subagent across all slices (`$subagents`; one per group only when large); brief: the design frames, the slices' IDs, the repo root; sources in [examine-work](../examine-work/SKILL.md)'s order. Returns, with `path:line`:
  - **Fit**: the owning module owns this today; the pattern to follow
  - **Prefactor**: what must change first so a slice lands small, behaviour unchanged
  - **Blast radius**: every consumer of each changed interface or data shape, by module, with counts
  - **Overlooked**: entry points, writers, jobs, permissions, existing rows the Miro board misses or contradicts
  - **Seams**: each E's seam exists, or must be built
- The repo changed in the Miro board's modules since the commit in board status Ready for tickets → re-typecheck the Interfaces code as stubs in a scratch worktree, never merged
- Sort each finding by the stop rule: below it → an `implementer's call` Decided row; above it, or a failed typecheck → step 1's Fails path
- Findings that shape slicing → revise: prefactor first; wide blast radius → **expand–contract** (add new form; migrate callers in batches, each blocked by the expand; remove old form, blocked by every batch)
- Show the breakdown: per issue title, blocked by, what it delivers, IDs, rough days; the sum against the Goal's appetite (over → back to the spec owner); the critical path; the coverage table; the Project Status per issue (where repo docs put agent-filed work; silent → ask). Ask: granularity, edges, merge or split
- Done: every slice checked; the user approved the breakdown and Project Status

## 5. Write

One file per issue, the body exactly as it will be filed:

````markdown
Spec: [<board title>](<board link>): context; this issue is the contract
Builds: [<frame>](<frame link>), … (S1, E1–E4, M1, I1–I2, C1)
Real gap or conflict → comment the question here naming its owner (<name>, decides <kind>), set Project Status to Backlog, end your run.

## Scope

<what is true when this slice lands, from the user's or operator's side; the story or stage it serves>
<visible texts and states this slice owns from Decided rows no example covers>
<the part of each picture's twin this slice builds>

## Implementation

Owning module: <module>; uses <modules> (direction per Change map)

```ts
<only the interface items this slice introduces or changes; board IDs stripped>
```

- Uses, built by blockers: `<name>` (#<N>), …
- Data: <shape, state change, migration, from the Data frame>
- Names: <term> = `<CodeName>`, from Terms
- Fixed, cross-module only: the interfaces above, ownership, names, stored data, dependency direction, seams
- Yours: everything inside each module, behind the Fixed interfaces; the Miro board's `implementer's call` rows are suggestions

## Acceptance criteria

- [ ] <E-ID> <Title>: given …, when …, then …; tested at <seam>

## Out of scope

- <Out of scope lines a builder of this slice would reach for>
- <neighbouring slice>: <its issue title>
````

- Self-contained: the builder may never open the Miro board; copy the slice's part once, link for context
- Implementation copies the Miro board: code verbatim, names only from it
- Durable: names, types, behaviour; no file paths, line numbers, step lists
- IDs once in Builds plus each criterion's E-ID; no `D` IDs in the body; a prefactor's Builds cites the IDs of the issues it unblocks
- New term → criterion "repo glossary gains <UI word> · <code name> · <meaning>", backed by a Decided row authorising the glossary edit
- Prefactor: Scope = target shape, behaviour unchanged; criteria = existing checks stay green + the new shape exists. Expand–contract: expand = both forms work; batch = no caller of the old form left in <modules>; contract = old form gone
- AFK: every choice fixed or labelled `<topic>: implementer's call`; hunt TBD, "e.g.", "or", "consider"
- Title: the outcome in domain words, ≤12 words. Budget: Scope + criteria fit one screen; body ≤ ~800 words plus code; over → split the slice, never cut criteria
- Done: one body file per approved slice; coverage table unchanged

## 6. Check provenance and AFK

Fresh subagents in parallel on the full drafts; again after a revision, on changed lines and on issues whose criteria or blockers changed:

- **Provenance**: the Miro board text, the user's messages each with the message it answers, the drafts; not your reasoning. Returns every line it cannot trace, every contradiction, every path, line number or step list
- **Cold read**: the drafts and read access to the repo, nothing else. Returns every question it would ask before building, every criterion no test or observation can check, every open choice not labelled implementer's call
- Sort by the stop rule: fill from the Miro board, cut, or an implementer's call; above it → step 1's Fails path
- Done: all come back clean

## 7. Show

- In chat: the breakdown table; the diff since the approved breakdown; the implementer's-call rows for veto; a link to each body file
- The behaviour owner approves Scope + criteria, the technical owner Implementation; one "ok" each, per issue or explicitly for all listed
- Done: both approved every body

## 8. Publish

- Repo from the header; tracker conventions from its `AGENTS.md`/`CLAUDE.md`
- Blockers first: `gh issue create -R <owner>/<repo> --title … --body-file <file> --blocked-by <N,…> --parent <N> | --milestone <name>`
- Project Status from step 4, per [issue2thread](../issue2thread/SKILL.md)'s Issue tracking
- Re-read each issue: body, `blockedBy`, parent, Project Status
- Miro board, one write: header Issues link = the milestone's or parent's issue list; the implementer's-call rows from steps 4 and 6 on Decided; board status → Ticketed; no issue rows on the Miro board
- Report per issue: link, Project Status, blockers; the frontier, ready to dispatch
- Done: every issue verified; header links the issues; board status Ticketed
