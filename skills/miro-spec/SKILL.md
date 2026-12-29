---
name: miro-spec
description: Work out with the spec owner in chat, one item at a time, what will be built, and write each approved item onto one Miro board until it is ready for /miro-tickets.
disable-model-invocation: true
---

# Miro Spec

> "The surface is the chat. The Miro board is the artefact."
> "This is the part where I, as a human, get to know what's going to be built. After this, it's a black box."
> "You build one diagram, you show it to me. I say looks good, then it goes to the board."
> — Paul, spec owner

- **Chat**: where the spec owner reviews and decides, at every step, architecture and interfaces included. You dig out every fact, work out the plan, and bring it **one thing at a time**: one diagram, one service list, one interface; back and forth until ok.
- **Miro board**: the truth, what will be built. An item enters it only after the spec owner's ok in chat; after each write you name exactly what you added. `/miro-tickets` reads only the Miro board.
- **Log folder** `~/.miro-spec/<board id>/`: `log.md` (template below), `facts.md` (each fact with `path:line` or URL), `board-ids.json`, `snapshot.json` (the board's text after your last write), the Miro grammar files, `interfaces.ts`. It outlives compaction, reboots and worktrees.

**After a compaction**: re-read this file and log.md; say in one line which step you are in before the next action.

- How every message reads, the stop rule, how to ask, what to dig for per step → [GRILL.md](GRILL.md); read before the first message
- Miro board frames, diagrams, Miro calls → [BOARD.md](BOARD.md); read before the first Miro call

## Flow

```
   chat: one thing at a time                                    Miro board
0  Open           answer the user's questions; facts dig silently
1  Scope          where we are · where we go · in / out           ──ok──► Scope
2  Behaviour      per story: rules → example + failure;
                  each screen in 5 states                         ──ok──► Behaviour
3  Architecture   one diagram today → target; options if real;
                  walk one story through it                       ──ok──► Architecture
4  Services       the code services: one picture, ts shapes       ──ok──► Services
   Data           each table change: adds-only or breaking        ──ok──► Data
5  Interfaces     one service at a time                           ──ok──► Interfaces
6  Final check    fresh reviewer: what can go, then what is missing ─ok─► Ready for tickets
   /miro-tickets  slices, order, blockers                         ──ok──► GitHub
```

## Every step

- **One thing per message**, in GRILL.md's form; up to 5 decisions, each with your recommendation
- **Background** work digs facts (`$subagents`) or drafts the one next thing, silently; what reaches the spec owner is one proposal
- **ok → Miro board**: on the ok, D rows into log.md; the write runs in the background per BOARD.md (Writes), exactly what was shown, nothing added; its "Added" line rides on your next message (GRILL.md)
- **Terms**: a new UI word or code name comes with the item that introduces it, as one line (UI word · code name · meaning), and is ok'd with it
- **Why**: every approved item carries a one-line why on the board, a picked option also why not the others; who, date and quote live in log.md; open questions live in log.md and chat
- **Going back**: a later step shows an approved item must change → before → after in chat, with every frame it touches; ok → update all of them; D row `Replaces: Dn`. Board status `Ready for tickets` → back to `Drafting`, the final check again on those frames; `Ticketed` → stays, next `/miro-tickets <board>` updates the issues
- **Nothing to change** → one line: "No table changes — ok?"
- **Late scope**: an addition after Scope's ok comes with a cost line (what it adds, to which steps) before its yes
- **Smallest first**: every step's first proposal is the smallest version that solves the Problem, built from what the repo has, a library ships or a product sells; it grows on the spec owner's word
- **My addition**: a story, screen, service, table, setting or threshold that the asked-for behaviour works without, a reviewer's idea included, gets its own line: `My addition: <what> · costs <what it adds to build and run>`. The spec owner's ok puts it in; a reply that passes over it (another topic, a question back) leaves it out, and it is logged as in only with the ok quoted
- **House rules**: the repo's `AGENTS.md` / `CLAUDE.md` bind every draft; they stay in the repo, off the board

## Log

```markdown
# <title>
Repo <owner/repo> @ <commit> · Spec owner <name> · Requester <name>: "<their words>" · Miro board <link>

## Questions
| Q | Question | Recommendation | Asked | State |
|---|---|---|---|---|
| Q1 | Who gets the chat? | everyone with department access | 1 | open |

## Decisions
| D | Decision | Why | Who | Date | Quote | Replaces | Board |
|---|---|---|---|---|---|---|---|
| D4 | Everyone with department access gets the chat | no coder role exists | Paul | 2026-12-20 | "1 ok" | refines D2 | pending |
```

- State: one of `open`, `answered Dn`, `parked`, `withdrawn`. Replaces: empty, `Dn` or `refines Dn`. Board: one of `pending`, the frame name, `log only`
- Append-only: rows are never reordered or rewritten; only Asked, State and Board cells change
- A no → a D row starting `Rejected: <what>, because <why>`; every subagent brief carries all of them
- A stated rule ("the chat only reads") → a D row in their words; a conflict with it is your design problem inside the rule

## 0. Open

- Miro board link → **resume**: read log.md and the Miro board (BOARD.md, Read); compare with snapshot.json and list unresolved comments; first message: what others changed since your last write (who, frame, what), each kept or undone by the spec owner; then the first step not done
- No link → **new**: one line with the board name; ok → create it per BOARD.md (Create), Header frame only
- Open by answering the user's own questions from the request, then start Scope
- Facts subagents start at once, in the background: today's services, stores, every writer and reader of the data touched, how it deploys; the repo's glossary, layering and house rules; the resources given; where the thing is not possible today. Sources: repo → pinned library source (`.repos/<lib>`, `node_modules/<lib>`) → docs → web; memory only as a lead
- Done: Header exists, log folder exists, the user's questions answered, facts.md filling with blockers on top

## 1. Scope

Built up over two or three messages, redialled through questions until ok:

- **Problem**: the requester's words verbatim when given, else the spec owner's
- **Where we are · where we go**: a few lines each
- **In / out**: a table of build pieces (piece · exists, bought or new · in or out, recommended); out = what a reader would expect, dropped on purpose, with why
- **What someone will notice is different**: one sentence; it becomes the Header's goal
- **Must keep working**: a list
- Done: all five ok'd and on the Scope frame

## 2. Behaviour

- Stories from the in pieces: who (a role, human or machine) does what; the story list is one message
- Then one story per message: its rules; per rule one example, and one failure as "if X, then Y"; plain words, concrete values
- Each screen a story touches, one per message, in 5 states: normal · empty · loading · error · partial (ASCII mock or rendered HTML)
- Infra work: the stories are an operator's or a machine's; no screens
- Done: every in piece is reached by a story; every rule has one example and one failure; every screen has its 5 states; all ok'd and on the Behaviour frame

## 3. Architecture

- **One** drafter subagent, from facts.md and the approved board content: one diagram, today → target, with the services involved. A real choice → two options plus "change nothing", each with its trade-off
- In chat per BOARD.md (Diagrams); the spec owner picks
- **Walk** one story, the one crossing most services, through the picked diagram step by step: each step names the arrow it uses. A missing arrow, a service without the data it needs, an order or concurrency problem → one finding per message; a fix → the diagram shown again
- Done: the picked diagram ok'd with why and why not; the walk left nothing unresolved; the Architecture frame passes mapparse and you looked at its PNG

## 4. Services and Data

- **Services**: a service is a code service; in Effect code a `Context.Service` class. Architecture shows packages and processes; Services goes one level inside them. Goal: the spec owner sees which services are new or changed, where each lives, and where each important part does what. One message:
  - **Picture**: the form that shows this change best; pick it per case: a request sequence, a dependency map, a handshake, a state machine, a flame chart …; rendered HTML when ASCII can't carry it
  - **Shapes**: one ts block, each new or changed service as its real class with its file path, every method with name and parameters and one comment; structs and errors wait for Interfaces
  - A new failure the user sees → a failure example on Behaviour (going back)
- **Data**: each table change marked adds-only or breaking, with who reads that table today (facts, `path:line` in chat); breaking = add new → move readers → remove old, three separate steps
- Done: both ok'd and on their frames, or closed as one line each

## 5. Interfaces

Interfaces are what crosses between services: service shapes, schemas, events, errors, stored columns. Bodies, wiring, packages, lint and runtime stay with the builder.

1. **Draft**: one drafter subagent, continued with SendMessage, writes the shared contract first (ids, shared structs, events, errors), then one service at a time, at most one ahead of the one shown. More than 5 services → per-service drafters, each importing the approved contract. Brief: the approved board content, facts.md, Rejected rows, house rules, the repo's patterns and real type names
2. Every failure example becomes a typed error or is designed away (say which); illegal states become tagged unions; note who may call it and what could leak
   - Each new service, type, helper or variable names the closest thing the repo, a library or the platform already ships, read in its source or docs, and why that isn't enough; it is enough → use it, the new one goes
3. Optional, once per draft: `tsc --noEmit` on `interfaces.ts` in the log folder, importing real repo types through a tsconfig beside it that extends the repo's
4. **Review**: a fresh subagent with `$codebase-design` (+ `$effect-design` for Effect code) judges the interfaces only, never runtime; at most 2 rounds; its facts you fix, its questions go to the spec owner; what is left after round 2 → the builder's call if below the stop rule, else one question
5. **Show** the shared contract first, then one service per message, ≤30–40 lines in one ts block (a larger contract split: ids, structs, events, errors): one real caller with its file path, before → after (only after when the caller is new) → signature → data structs → errors; under it, one line per new thing: what already ships and why it isn't enough
- Done: the shared contract and every service ok'd and on the Interfaces frame; every failure example maps to an error or "designed away"

## 6. Final check

- A fresh read-only subagent that never saw the chat or the log; it gets the Miro board as read (BOARD.md, Read) and the repo. It answers in this order:
  1. What can go: every story, service, table, setting and interface the Problem is solved without
  2. What is missing: every example traces to an interface or a table; one name per thing across frames, Terms, glossary and code; how do we see it working; how do we roll back. Graded blocker · should · nit
- The cuts first, as one message; then one finding per message with the smallest fix, a fix that adds a piece being a My addition; the nits together as one item; fixes follow going back
- "How we see it working" and "how we roll back", once ok'd → the Scope frame
- Done: every cut decided; no blocker or should left; the spec owner's ok → board status `Ready for tickets <date> @ <commit>`; next: `/miro-tickets <board>`

## End of the session

- snapshot.json holds the board's text after your last write
- Last message: what was added to the Miro board this session (frames, links), parked questions, the open ones, the next step
