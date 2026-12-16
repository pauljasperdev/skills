---
name: miro-spec
description: Grill the people behind a feature, technical or not, and write the whole spec onto one Miro board as decisions land, until it is ready for /miro-tickets.
disable-model-invocation: true
---

# Miro Spec

The board **is** the spec: behaviour and design on one Miro board, no second copy. You grill and find facts; humans decide; the board fills as answers land. After `/miro-tickets`, AFK agents build from it and nobody looks again until pre-merge: the bar is an implementer who never has to ask.

- The board contract: frames, IDs, marks, tables, the stop rule, async input, privacy, Miro calls → [BOARD.md](BOARD.md)
- What to ask per part → [GRILL.md](GRILL.md)

## Who supplies what

| Kind | Who | On the board |
|---|---|---|
| **Decision** | a human, answering one specific question or shown item; below the stop rule (BOARD.md), you | its frame + a Decided row: decision, who, date, quote where wording matters |
| **Fact** | you, via subagents: repo, docs, web | the frame it bears on, with its source |
| **Proposal** | you, subagents, prototypes, other boards and issues, unsigned async input | its frame, marked Proposal, until a human accepts it |
| **Question** | anyone; the person present can't decide it | Open: question, owner (a named person), kind, Blocks |

- Facts are yours to look up; humans get only the decisions the stop rule lets through
- "Yes" to a question → its recommended answer, as worded, is decided
- "Looks good" to a summary or a whole frame → decides nothing; ask item by item
- "You decide" → show your concrete proposal, ask "yes to this?"
- A non-technical "yes" to a technical item, or a technical "yes" to behaviour they may not decide → Open with the right owner
- A change that contradicts an earlier decision → ask its author, or Open with them as owner

## 1. Open the board

- Board link given → **resume**: full-board read per BOARD.md (Writes and reads); handle every comment, hotspot and note per BOARD.md (Async input)
- Else **new**: create the board per BOARD.md (Create a board); header: title, one-line goal, board status Drafting, repo; people and parent `to ask` until the first round
- Resources (issues, other boards, docs, screenshots): read; link from the header; their content is proposals until a human confirms it here; screenshots and patients per BOARD.md (Privacy)
- Done: board open, header current, Open read

## 2. Find today's facts

- Subagents (`$subagents`), in parallel, before the first round; every node, arrow and field with its source (`path:line`):
  - **Today map**: C4 container + components of this area: modules, screens, stores; **every** writer, reader and exit of the data it touches: request handlers, jobs, AI, imports, clipboard, export; similar features, tests
  - **Data anatomy**: one real record's shape (invented values); the existing state machine: statuses, transitions, who may fire each
  - where the thing is **not** shown or possible today
  - the repo's glossary and layering rules (`AGENTS.md`, `GLOSSARY.md`, the docs they point to)
  - the resources from step 1
- Sources in order: repo → pinned library source (`.repos/<lib>`, `node_modules/<lib>`) → library docs → web; memory and nearby code are leads
- You draw both maps per BOARD.md (Maps), sources beside them: facts, confirmed by the technical person in part 2
- A fact stated in a question is verified this session, with its source
- Done: both maps on the board, read back clean; you can open the first round with concrete cases from today ("Today a resident's open letters stay in their own list while they are on leave. Should a colleague take them over?")

## 3. Grill

`$grilling` runs the rounds; its design tree follows the parts below: a part's questions reach the frontier once the parts it needs are Done. Resume: Open items owned by the person present first, then the first part not yet Done. Questions per part: GRILL.md.

| # | Part | Needs | Done |
|---|---|---|---|
| 1 | Problem | – | one concrete case today; who suffers; the Today flow drawn from it, confirmed: "is this what happens today?" |
| 2 | Today map | – | the technical person confirmed Today map and Data anatomy element by element: no writer, reader or exit missing |
| 3 | Outcome | 1 | shape picked (Shapes before detail); observable lines, false today, true after, each a result, never the mechanism; what must keep working |
| 4 | Target flow | 3 | the picked shape's flow, Today flow's names; confirmed: "is this what you'd see?"; refactor or migration: Outcome's keep-working lines instead |
| 5 | Change map | 2, 3 | Today map copied, every element marked; `moves` arrows; a hotspot beside each node an Open question is about; arrows follow the repo's layering; every rule has one owning node; the feature type's drawings (below) drawn; the technical person confirmed it |
| 6 | Users | 3 | every role, human and system, with what it may and may not do here; every job and outside system on the Change map among them |
| 7 | User stories | 4, 6 | the users' journey along the Target flow, start to end; each: role, want, so that |
| 8 | Examples | its story | per rule ≥1 example; per story ≥1 failure example; Givens in Data anatomy's real shapes |
| 9 | Pictures | alongside 7–8 | every new or changed screen state an example names, after-state; before only when it helps the person decide |
| 10 | Terms | alongside all | every NEW UI word and NEW code name this spec introduces has one Terms row; existing glossary words used as defined |
| 11 | Out of scope | alongside; sweep after 8 | every adjacent idea raised sits in a story or here |
| 12 | Interfaces | 5, 8 | every new or changed Change map arrow carries its I-IDs; every example's "when" is a call, event, or action on a named screen, its arrow in Examples' Arrow cell; every failure a named error; the code typechecks as stubs in a scratch worktree and passes the repo's static rules (lint, unused exports): a subagent, never merged; a failure is a design finding |
| 13 | Data | 12 | every new or changed store on the Change map carries its C-IDs: owner, shape, migration of existing data, deletion; or "no stored change" decided |
| 14 | Seams to test | 8, 12 | every example has one seam, on an arrow: existing first, highest possible |
| 15 | Risks | all; write any the moment it shows | every risk has a decision (handle, cut, accept) or an Open item |

Behaviour parts: 1, 3, 4, 6–11. Design parts: 2, 5, 12–15.

- **Problem before solution**: people arrive with a solution; record it as a proposal and walk back to what goes wrong without it, or the board specs the first idea
- **Shapes before detail**: once Problem is Done, show 2–3 shapes side by side: the pitched one, the simplest one that fixes the Problem case, a third only if real; each a fat-marker change map on the Today map (boxes and arrows, no internals), cost = count of new and changed boxes and arrows, plus rough days (subagent). The human picks → Decided row; the others → Out of scope
- **Target after the pick**: Target flow and Change map wait for the picked shape; drawn earlier, they lock in the pitch
- **Drawings by feature type** (BOARD.md Layout): UI → screen anatomy in Pictures, today's screen regions with their component names; async job, transaction, race → Runtime, a Mermaid sequence; infra → Deployment: processes, queues, schedules, stores; refactor or migration → Stages, today → each shippable stage → target, the `moves` arrows its content
- **Cuts**: a recommended cut never touches the story that fixes the Problem case; the pitch's extras go first
- Interfaces, Data and Seams start per story once its examples are Done; it need not wait for every story
- **Edge and failure examples**: you draft each story's from GRILL.md's edge list as numbered Proposal rows, show them, ask "yes to E5–E11 as shown?"; a yes decides exactly those IDs; ask one by one only about rows the person rejects or changes

### Audience

- **People**: ride with the first Problem question, in plain words: name, role, what they decide, who else must agree, parent issue or milestone. Technical or not: inferred from the role. Exact Miro display name: only of people who will leave async input. Resume: skip people already on the header
- **Language**: always that of the person present
- **Questions carry their content**: paste exactly what is being decided into the message, numbered, ≤8 rows per "yes to …"; the board link is extra; one decision per question
- **Non-technical**: behaviour parts only. Overrides `$grilling`: ≤5 questions per round, most-blocking first; the round's answers on the board before the next
  - their words: what they see, click, read, receive, in the product's UI language
  - every question a scenario with invented names and values: "Dr. Lenz opens Dr. Kim's open letter while Kim is on leave. What should he be able to do?"
  - show first: the Today or Target flow, or a mockup in Pictures; link the frame in the question, ask "is this what you'd see?"
  - a technical question surfaces → Open, kind technical, owner a technical person; move on
- **Technical**: design parts, and behaviour they may decide
  - every design proposal grounded by subagents reading the repo: the repo's existing pattern first, its `path:line` in your message, not on the board; new pattern only when none fits, with the reason
  - `$codebase-design` for modules, interfaces, seams; `$effect-design` in Effect code
  - interfaces as code widgets with IDs; a real choice → two side by side
  - behaviour they may not decide → Open, kind behaviour, owner who may
- **Both**: all parts; behaviour still in scenarios and pictures
- **Several people**: attribute each answer to its speaker; disagreement → Open, owner the one who decides
- Code contradicts what a human says → ask at once: "The code lets only the author see a letter in their own list; you said colleagues see it too. Which is right?"

### When talk can't settle it: tools, a human still decides

- Missing fact → **research**: a subagent reads primary sources; the fact goes onto the frame it bears on, with its source
- "How should it look?" → **mockup** on the board: two or three different layouts side by side; the human picks
- "Does this logic hold?" → **logic prototype**: one HTML file, buttons in domain words, the full state shown after each click; linked from the board, thrown away after
- "Does the code or library allow this?" → **spike** in a scratch worktree, never merged; the finding is a fact with its source

## 4. Write the board live

- Each round's answers land per Who supplies what, in one batched write per BOARD.md (Writes and reads)
- Open item answered → State `answered`, Answer = the new `D` ID
- Done: every answer of the round on the board, or its write running, before the next round starts

## 5. Readiness gate

Run when every part looks Done, or when asked; after pending writes land.

- **AFK review**, one pass, even while Open has rows: a fresh subagent; brief: the board (maps as `scripts/mapparse.py` output), the repo, step 3's Done column pasted (it never saw this skill); "build this feature from the board alone; list every question you'd have to ask, every contradiction between board and code, every Done that fails". Findings ranked, one line each, filtered by the stop rule (BOARD.md): a fact → fix it; a decision → Open with owner, back to step 3
- **Appetite**: a rough size of the whole spec (subagent, or the technical person) against Outcome's appetite (none set → ask the spec owner for one); over → back to the spec owner with what to cut, per Cuts (step 3), before Ready
- Ready when all hold:
  - Open clear (BOARD.md)
  - every part's Done in step 3 holds
  - every map passes `scripts/mapparse.py` (BOARD.md, Maps)
  - no proposal mark left: each accepted (Decided) or removed
  - every Decided row has who and date
  - header complete: title, goal, people with roles (Miro display names where asked), repo, parent or `none`
  - no unresolved comment, hotspot or human note on the board
  - one name per concept across board, Terms, repo glossary and interface code
- Done: every check passes; the spec owner confirms → board status Ready for tickets, Decided row; tell them: "/miro-tickets may still bring back questions that change what users see or a ticket's cut; nothing else."

## 6. End the session

When the person leaves, or no Open item or part on the frontier is theirs; after pending writes land:

- Open: every item has a named owner, a kind, Blocks
- Board status: Drafting, or Ready for tickets after step 5
- Tell them:
  - decided this session: count + frame links
  - your stop-rule rows, for veto
  - Open per owner
  - next: `/miro-spec <board>` with `<owner>` on `<items>`, the earliest part first; or `/miro-tickets <board>`
- Done: the next session can start from the board alone
