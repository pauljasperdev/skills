---
name: miro-spec
description: Interview the people behind a feature or an infra change, then write the spec onto one Miro board once per phase, until it is ready for /miro-tickets.
disable-model-invocation: true
---

# Miro Spec

The Miro board **is** the spec: what gets built and how its modules meet, so agents build `/miro-tickets`' GitHub issues AFK without asking. You find facts and draw; humans decide. The interview runs on the **log**; the Miro board is written once at the end of each phase (Draw also writes its maps first, for the human to confirm there); everything downstream reads only the Miro board.

**After a context compaction**: re-read this file and BOARD.md, then log.md; say in one line which phase and step you are in before the next action. The log and the Miro board are the state; a rule carried in the summary never overrides this file.

- Miro board contract: layout, frames, IDs, marks, maps, stop rule, Miro calls → [BOARD.md](BOARD.md)
- How to ask, and what per part → [GRILL.md](GRILL.md); read it before the first question

## Flow

```
0 Open       Miro board header, log folder, kind
1 Facts      subagents, silent                          → facts.md (sources live here, never on the canvas)
2 Interview  problem, goal + appetite, shape as picture → log.md, ≤8 per message        → Miro
3 Draw       today → target / change map, ONE agent     → Miro; the human confirms the picture;
             then stories + examples / checks along it  → Miro
4 Design     interfaces as ts, reviewed with $codebase-design (+ $effect-design), typechecked as stubs → Miro
5 Check      AFK review, readiness check                → /miro-tickets reads only Miro → GitHub issues
```

## Kind and parts

**Feature**: someone sees or does something new. **Infra**: topology, deployment, migration, a program of stages; no screen changes. Mixed → feature parts plus the infra drawings.

| Part | Kind | Phase | Done |
|---|---|---|---|
| Problem | both | 2 | one concrete case today: feature, from a user's day ("Mon Lenz finds Kim's letters only in the department list"); infra, what can't be done ("rc.4 can't reach staging: no stack, no role") |
| Goal | both | 2 | ≤5 lines false today, true after, each a result, never the mechanism; what keeps working; appetite in days or weeks |
| Shape | both | 2 | 2–3 shapes shown side by side as pictures with cost; a human picked one (Decided); the others Out of scope. Feature: fat-marker change on today's boxes. Infra: topology or stages, what runs where per environment and how a release moves |
| Today | both | 3 | Today map confirmed by the technical person: no writer, reader or exit missing; feature: Today flow too |
| Change | both | 3 | Change map: Today map copied, every element marked, arrows follow the repo's layering, every rule one owning node; feature: Target flow; infra: the Deployment frame, per environment; a human confirmed it |
| Stories | feature | 3 | every role, human or machine, acting on the Change map has a story along the Target flow, or an Out of scope line |
| Examples | feature | 3 | per story the happy path + ≤2–3 edges that change the build; each Given reachable on the Target flow; each a seam |
| Pictures | feature | 3 | every new or changed screen state an example names: after-state, screen anatomy (region → component) |
| Stages | infra | 3 | each shippable stage: what runs where after it, what keeps working, how it rolls back |
| Checks | infra | 3 | per stage the observable checks (when → then) + ≤2–3 failures that change the build; each a seam |
| Interfaces | both | 4 | step 4's Done |
| Data | both | 4 | every new or changed store: owner, shape, migration of existing data, deletion; or Decided "no stored change" |
| Terms | both | any | every new UI word and code name has one row; glossary words used as defined |
| Out of scope | both | any | every adjacent idea raised sits in a story, a stage or here |

A risk becomes a Decided row (handle, cut, accept) or an Open row the moment it shows.

## Who supplies what

| Kind | Who | Recorded as |
|---|---|---|
| **Decision** | a human, answering one specific item; below the stop rule (BOARD.md), you, Who `agent`, for veto | log D row: ID, decision, who, date, quote |
| **Fact** | you, via subagents: repo, docs, web | facts.md line with its source; on the Miro board only as drawn content |
| **Proposal** | you, subagents, outside sources, unsigned notes | Proposal mark (BOARD.md) until a human accepts it |
| **Question** | every question you ask | log Q row: question, owner, what it unblocks; answered → the D row cites it; open at phase end → Open with an owner |

- A no → D row `Rejected: <what>, because <why>`; every subagent brief carries all Rejected rows
- A stated human rule ("all clinics deploy in sync") → D row in their words; a conflict with it is your design problem inside the rule, asked at most once
- "The owner handles it" → D row `<topic>: <owner> handles`; never asked again
- A change that contradicts a D row → ask its author once, both texts shown; yes → new row `Replaces: D3`
- Code contradicts a human → ask at once, both sides in words
- Reply rules ("ok", "you decide", "what?"): GRILL.md

## Phase end

Each phase ends the same way: one agent writes that phase's frames plus the log rows so far to the Miro board, in the background, per BOARD.md (Writes and reads); each changed frame read back per BOARD.md (Before a link); then one message: frame links, your agent rows for veto, the next phase.

## 0. Open

- Miro board link given → **resume**: full read per BOARD.md (Read); every comment, hotspot and note per BOARD.md (Async input); log folder from the header; continue at the first part not Done
- Else **new**: create per BOARD.md (Create); only the Header frame now; other frames come with their content
- Log folder `~/.miro-spec/<board id>/`: `log.md`, `facts.md`, `board-ids.json`, `miro-notes.md`; it outlives compaction, reboots and worktrees
- Kind: from the request; unclear → the first question
- People and parent from context, as one veto line in the first message ("You decide, Dominic reviews, parent: milestone Production. Change any?")
- Done: header written (title, goal, kind, board status Drafting, repo, people, parent, log path); log folder exists

## 1. Facts

- Subagents (`$subagents`), parallel, background: today's modules, stores, and every writer, reader and exit of the data touched; how it deploys today (infra: accounts, environments, stacks, roles, state); the repo's glossary and layering rules (`AGENTS.md`, `GLOSSARY.md`); the resources the user gave; where the thing is **not** possible today
- Sources: repo → pinned library source (`.repos/<lib>`, `node_modules/<lib>`) → library docs → web; versions and names from the repo, memory only as a lead
- Done: facts.md, each fact with `path:line` or URL, blockers on top; you can open with a concrete case from today

## 2. Interview

`$grilling` runs it under GRILL.md's rules; each answer lands in log.md the moment it is given. Order: Problem → Goal → Shape. Resume: Open rows owned by the person present first.

- **Problem before solution**: a pitched solution → Proposal row; walk back to what goes wrong without it
- **Shape**: show 2–3 shapes as pictures in chat (ASCII in a code block, ≤15 lines each): the pitched one, the simplest one that fixes the Problem case, a third only if real; cost = new and changed boxes and arrows + rough days (subagent). The human picks, always, even under the stop rule; "you decide" → show your pick, ask "yes to B?"
- **Cuts**: a cut never touches what fixes the Problem case; the pitch's extras go first
- Phase end: Problem, Goal, Shapes (the picked one marked), Out of scope
- Done: shape picked by a human; Problem, Goal, Shapes on the Miro board

## 3. Draw

- **One** agent draws from facts.md and the picked shape: Today map, Change map; feature: Today flow, Target flow; infra: Deployment (per environment), Stages. One drafter owns the whole picture
- Show the frame links + ≤5 lines per map on what changes; ask "is this what runs today?" and "is this what you'd see?"; a correction → the same agent redraws
- Then stories and Examples (feature) or Checks (infra) along the confirmed picture: you draft them as Proposal rows; a subagent checks each Given is reachable on the Target flow or Stages before they are shown
- Phase end: stories, Examples or Checks, Pictures, Terms; maps pass mapparse (BOARD.md, Maps)
- Done: a human confirmed Today map and Change map; every story's rows decided; all on the Miro board

## 4. Design

1. **Drafts**: one subagent per changed module on the Change map, parallel. Brief: the Change map (mapparse output), D rows, Rejected rows, a **not a topic** list (decided or out of scope), facts.md, the repo; existing config or secrets read as today are not an interface; the repo's pattern first; versions and names checked in the repo. Returns TypeScript in the repo's idiom: services, methods, errors, data shapes; I-IDs per Change map arrow; every example's "when" a call, every failure a named error
2. **Consistency**: a fresh subagent reads all drafts together: shared types, names, ownership, dependency direction. Nothing from 1 reaches the human before it comes back clean; "the drafts fit together" only after that
3. **Review**: a fresh subagent with `$codebase-design` (+ `$effect-design` for Effect code); hunts optional params, env-presence branches, repeated stage unions, leaked vendor types. Reports facts and questions, fixes only below the stop rule; you sort each: fact → fix; decision → the human
4. **Typecheck**: the stubs compile in a scratch worktree, never merged, and pass the repo's static rules (lint, unused exports); a failure is a design finding
5. After any change, 2–4 again; "ready" only after a clean run
- To the human: ts blocks + ≤5 bounded choices per message
- Phase end: Interfaces, Data
- Done: 2–4 clean on the final drafts; every choice decided by a human; on the Miro board; the log flushed: every log row on Decided or Open, counts match

## 5. Check

1. **AFK review**: a fresh subagent gets the Miro board as read (maps via mapparse), the repo, the parts table's Done column; "build this from the Miro board alone; list every question you'd ask, every contradiction with the code, every Done that fails". Facts and questions only; sorted by the stop rule; a decision → back to the phase it belongs to
2. **Appetite**: a rough size against Goal's appetite; over → Scope cut
3. Ready when all hold: the log flushed (step 4); the picked shape is a human's D row; Change map confirmed; step 4 clean; the Interfaces code typechecks again as stubs on today's repo; Open clear (BOARD.md); no Proposal mark; every D row has who and date; header complete; maps pass mapparse; no unresolved comment, hotspot or note; one name per concept across Miro board, Terms, glossary and code
- Done: all hold, the spec owner confirms → board status `Ready for tickets <date> @ <repo commit>`; next: `/miro-tickets <board>`

## Short path

"Fast", "lean", "just get to production" → say which of these you cut: Today flow, Pictures beyond changed screens, Terms, a third shape, edges beyond one failure per story or stage, the appetite sizing. Always kept: the shape pick, the Change map, step 4's review and typecheck, the readiness check.

## Scope cut

List every D row as keep or cut, get one yes from the spec owner, then redesign from the kept rows; cut rows get `Replaces:` rows; nothing builds on a reversed row.

## End the session

When the person leaves or nothing on the frontier is theirs:

- Mid-phase: log.md stays the record; only Open rows for other owners go to the Miro board
- miro-notes.md merged into BOARD.md (Mechanics, marked verified); tell the user BOARD.md changed
- Tell them: decided this session (count, frame links); your agent rows for veto; Open per owner; next: `/miro-spec <board>` with `<owner>` on `<items>`, or `/miro-tickets <board>`
- Done: the next session can start from the Miro board and the log folder alone
