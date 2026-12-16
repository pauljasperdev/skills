---
name: miro-tickets
description: Turn a finished Miro spec board into GitHub tickets, one vertical slice each, that agents build AFK until pre-merge.
disable-model-invocation: true
---

# Miro Tickets

The board is the spec; a ticket is one slice of it. A fresh agent builds each ticket **AFK** from the ticket and the repo alone, and nobody reads it again until pre-merge. Bar: a builder of any ticket has nothing left to ask.

The board contract (frames, IDs, board status, tables, the stop rule, reads, writes, links): [`../miro-spec/BOARD.md`](../miro-spec/BOARD.md). "Board status" is the header field; "Project Status" is the GitHub Project field.

## Provenance

- Every ticket line traces to a board frame
- The user's messages in this session may shape only slicing (boundaries, titles, blocked-by edges); anything else goes onto the board first
- Your and subagents' findings reach a ticket only through the board
- Slicing is your proposal until the user approves it

## 1. Gate

- Board link from the user; none → ask
- Board status **Ready for tickets** is the gate; re-check only:
  - Open clear (BOARD.md)
  - no unresolved comments
  - header names the repo, and the parent issue or milestone or `none`
- Board status **Ticketed** → **update mode**, steps 2–8 on the delta only:
  - S/E/I/C IDs cited in no Tickets Builds cell → new tickets
  - a `Replaces:` Decided row whose replaced row a ticket builds → edit that issue's body + comment what changed
  - that issue already in Project Status In Progress → comment only, and tell the user
- Not ready → no tickets; report each gap: frame, what is missing, owner (from Open, else the header person who decides that kind); on the user's OK add the gaps to Open, so `/miro-spec <board>` resumes from them
- Done: gate passes, update mode set, or gaps reported

## 2. Read the board

- Full-board read per BOARD.md (Writes and reads): text, code, picture twins; each map through `python3 -I ../miro-spec/scripts/mapparse.py`
- Index by ID: each story, each example (Title, story, seam), each module, interface item and data change (owning module), Terms with Code names, Out of scope
- Done: nothing on the board unread; every S, E, M, I, C indexed

## 3. Slice

- **Tracer bullets**: each ticket a thin end-to-end path through every module it needs, one fresh session
- A ticket = a path along changed elements of the Change map, screen to store; new area → the first is the thinnest, real interfaces wired
- **Verifiable alone**: each criterion's Given is reachable from the ticket plus its blockers; each code change has a criterion that observes it; never a test-only or interface-only ticket
- **Blocker edges**: each follows a Change map arrow from the blocked ticket's elements into one the blocker creates or changes, or the shared-interface rule: a shared interface is built by the first slice that uses it end to end; each names the outcome or interface the blocked ticket needs. Not an edge: release order; a shared small error or type (whichever lands first adds it; the other adds it if missing). Prefer a wide frontier
- A `moves` arrow → a prefactor ticket, blocking the slices whose path crosses the moved code
- Coverage, counted per ID:
  - every E in exactly one ticket's criteria
  - every S reached through its examples
  - every I and C introduced by exactly one ticket (expand–contract may touch them again)
- Done: draft breakdown + coverage table by ID, no gaps, no doubles; the critical path named

## 4. Check against the code

- One read-only check across all slices (`$subagents`; a subagent per group of slices only when large); brief: the design frames, the slices' IDs, repo root; sources in [examine-work](../examine-work/SKILL.md)'s order; existing codebase pattern first; every proposed export and seam held to the repo's static rules (lint, unused-export checks)
- Returns, with `path:line`:
  - **Fit**: the owning module owns this today; what code does the job now; the pattern to follow
  - **Prefactor**: what must change first so a slice lands small, behaviour unchanged
  - **Blast radius**: every consumer of each changed interface or data shape, by module, with counts
  - **Overlooked**: entry points, writers, jobs, permissions, existing rows the board misses or contradicts
  - **Seams**: each example's seam exists, or must be built
- The repo changed in the board's modules since Ready for tickets → re-typecheck the Interfaces code as stubs in a scratch worktree, never merged; failure = design finding
- Sort each finding by the stop rule (BOARD.md); below it → an implementer's-call row:
  - **design finding** (above it) → show it with a proposal written as the exact Decided row; the header person who may decide that kind decides → frame + Decided row; anyone else → Open with that owner, board status back to Drafting, stop
  - shapes slicing → revise: prefactor ticket first, blocking the slices that need it; wide blast radius → **expand–contract** (add new form; migrate callers in batches, each blocked by the expand; remove old form, blocked by every batch)
- Show the breakdown: per ticket title, blocked by, what it delivers, IDs, rough days; the sum against the board's appetite (over → back to the spec owner before any body); the critical path; the coverage table; the Project Status per ticket (where repo docs put agent-filed work; silent → ask; Todo is the dispatch queue). Ask: granularity, edges, merge or split
- Done: every slice checked; every design finding on the board; user approved the breakdown and Project Status

## 5. Write

One file per ticket, the body exactly as it will be filed:

````markdown
Spec: [<board title>](<board link>): context; this ticket is the contract
Builds: [<frame>](<frame link>), … (S1, E1–E4, M1, I1–I2, C1)
Real gap or conflict → comment the question here naming its owner (<name>, decides <kind>), set Project Status to Backlog, end your run.

## Scope

<what is true when this slice lands, from the user's side; the story it serves>
<visible texts and states this slice owns from Decided rows no example covers>
<the part of each picture's twin this slice builds>

## Implementation

Owning module: <module>; uses <modules> (direction per Change map)

```<lang>
<only the lines of the interface items this slice introduces or changes; board IDs stripped from comments>
```

- Uses, built by blockers: `<name>` (#<N>), …

- Data: <shape, state change, migration, from the Data frame>
- Names: <term> = `<CodeName>`, from Terms' Code name
- Fixed, cross-module only: the interfaces above, ownership, names, stored data, dependency direction, seams
- Yours: everything inside each module above, behind the Fixed interfaces; the board's `implementer's call` rows here are suggestions, not binding

## Acceptance criteria

- [ ] <E-ID> <Title>: given …, when …, then …; tested at <seam>

## Out of scope

- <board Out of scope lines a builder of this slice would reach for>
- <neighbouring slice>: <its ticket title>
````

- Self-contained: the builder may never open the board; copy the slice's part, once, link for context
- Implementation copies the board: code verbatim minus comments the code doesn't need, names only from the board
- Durable: names, types, behaviour; no file paths, line numbers, step lists; current names only where the ticket migrates them
- IDs once, in Builds, plus each criterion's E-ID; no decision IDs (`Dxx`) in the body; a prefactor's Builds cites the S/E/I/C IDs of the tickets it unblocks
- Acceptance criteria: one per E, with its Title and seam; edge and failure cases included
- New term → criterion "repo glossary gains <UI word> · <code name> · <meaning>", backed by a Decided row from the spec owner authorising the glossary edit; none → onto the board first
- Prefactor ticket: Scope = target shape, behaviour unchanged; criteria = existing checks stay green + the new shape exists
- Expand–contract: expand = both forms work; batch = no caller of the old form left in <modules>; contract = old form gone
- AFK: every choice fixed, or labelled `<topic>: implementer's call`; hunt TBD, "e.g.", "or", "consider"
- Title: the outcome in domain words, ≤ 12 words
- Budget: Scope + criteria fit one screen; body ≤ ~800 words plus the interface code; over → split the slice (step 3), never cut criteria
- Done: one body file per approved slice; coverage table unchanged

## 6. Check provenance and AFK

Fresh subagents in parallel, on the full drafts; again after a revision, on changed lines and on tickets whose criteria or blockers changed:

- **Provenance**: gets the board text, the user's messages each with the message it answers, the drafts; not your reasoning. Returns every line it cannot trace, every line that contradicts the board, every path, line number, or step list
- **Cold read**, one over all drafts: gets the drafts and read access to the repo, nothing else. Returns every question it would ask before building a ticket, every criterion it cannot check by a test or observation, every open choice not labelled implementer's call
- Sort by the stop rule (BOARD.md): fill from the board, cut, or record an implementer's call; a gap above it → step 4's design-finding rule
- Done: all come back clean

## 7. Show

- Show in chat only: the breakdown table; the diff since the approved breakdown; the implementer's-call rows for veto; a link to each body file
- The behaviour owner approves Scope + criteria, the technical owner Implementation; one "ok" each
- Done: both approved every body

## 8. Publish

- Repo from the header; tracker conventions from its `AGENTS.md`/`CLAUDE.md`
- Blockers first: `gh issue create -R <owner>/<repo> --title … --body-file <the approved body file> --blocked-by <N,…> --parent <N> | --milestone <name>`
- Project Status from step 4, per [issue2thread](../issue2thread/SKILL.md)'s Issue tracking
- Re-read each issue: body, `blockedBy`, parent, Project Status
- Board: one Tickets row per ticket per BOARD.md; board status → Ticketed
- Report per ticket: link, Project Status, blockers; the frontier, ready to dispatch
- Done: every issue verified; Tickets frame filled; board status Ticketed
