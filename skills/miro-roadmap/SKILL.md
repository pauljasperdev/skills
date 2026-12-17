---
name: miro-roadmap
description: Grill the people who decide into a Now / Next / Later technical roadmap on one Miro board, and keep it current as priorities change.
disable-model-invocation: true
---

# Miro Roadmap

The board **is** the roadmap: what gets built, in which order, and why, on one Miro board. You find facts and propose; humans decide; the board fills as answers land. Bar: anyone reading the board alone can say what is built now, what comes next, what waits, what is out, and why.

- The board contract: frames, IDs, marks, tables, Miro calls → [BOARD.md](BOARD.md)
- The methods, Anthropic's text unchanged: formats, MoSCoW, value vs effort, dependencies, capacity, changes → [METHODS.md](METHODS.md)

## Who supplies what

| Kind | Who | On the board |
|---|---|---|
| **Decision** | a human, answering one specific question or shown item | its frame + a Decided row: decision, who, date |
| **Fact** | you, via subagents: repo, tracker, docs | Today, with its source |
| **Proposal** | you, subagents, unsigned async input | its frame, marked Proposal, until a human accepts it |
| **Question** | anyone; the person present can't decide it | Open: question, owner (a named person), Blocks |

- The roadmap owner (header) decides lanes, order and cuts; the technical person decides effort and dependencies; value is the owner's unless they name someone
- "Yes" to a question → its recommended answer, as worded, is decided
- "Looks good" to a summary or a whole frame → decides nothing; ask item by item
- "You decide" → show your concrete proposal, ask "yes to this?"
- A change that contradicts an earlier decision → ask its author, or Open with them as owner

## Audience

- **Language**: always that of the person present
- **Questions carry their content**: paste exactly what is being decided into the message, numbered, ≤8 rows per "yes to …"; the board link is extra; one decision per question
- **Non-technical** owner: items in their words, what users or the team get; effort and dependencies go to the technical person (Open)
- **Several people**: attribute each answer to its speaker; disagreement → Open, owner the one who decides

## 1. Open the board

- Board link given → **resume**: full-board read per BOARD.md (Read); handle every comment, hotspot and note per BOARD.md (Async input); board status Agreed and the user brings a change → step 8
- Else **new**: create the board per BOARD.md (Create a board); header: title, board status Drafting, as of today, repos; the rest `to ask`
- Resources (plans, issues, docs, notes): read; link from the header; their content is proposals until a human confirms it here
- Done: board open, header current, Open read

## 2. Find today's facts

- Subagents (`$subagents`), in parallel, before the first round:
  - **repo**: its main areas; hotspots (files with the most churn in the last 6 months, `git log`); TODO/FIXME clusters; dependencies a major version or more behind; slow or flaky tests; what `AGENTS.md` and docs call fragile
  - **tracker**: open issues, milestones and work in progress (`gh`), grouped by area; the oldest open bugs
  - **plans**: roadmap, ADR and design docs in the repo; the resources from step 1
  - **constraints**: dates, contracts, regulations, deprecations (runtime, library, API end of life) the repo or docs name
- Each finding: one line, its source (`path`, issue link, doc); memory and nearby code are leads
- Today gets the facts; each pain or gap that could become work becomes a Proposal row in Candidates, citing its fact
- Done: Today filled with sources; every Proposal row traces to a fact

## 3. Frame the roadmap

`$grilling` runs the rounds from here; recommend an answer with every question.

- **Owner**: who decides this roadmap; who else must agree; the technical person
- **Goal**: what this roadmap is for, in one line: decide what we build and when, for whom (team, leadership, customers)
- **Horizons**: Now, Next, Later with dates from today; recommend Now = the next 6 weeks, Next = 6 weeks to 3 months, Later = 3 to 12 months
- **Grouping**: 2–4 themes, each with why it matters (METHODS, Quarterly Themes), plus Technical health; OKR-aligned only when the team already sets OKRs (METHODS), and then Key Results replace themes
- **Capacity**: engineers, the Now window, known overhead (on-call, holidays, other projects); the split, recommend 70 / 20 / 10 (METHODS, Capacity Planning)
- **Cadence**: when the roadmap is revisited, recommend monthly
- Done: header complete; Themes and Capacity frames filled; each a Decided row

## 4. Grill the candidates

Every candidate is an outcome, never a feature or mechanism: "Letters reach the GP the day the patient leaves", not "a fax queue". People arrive with solutions; record the solution as a proposal and ask what goes wrong today without it.

- Ask the owner for items the facts don't show: what users ask for, what hurts the team, what leadership expects
- Per row: Item (the outcome), Problem (today, citing Today), Theme, Kind (feature or health), Value (high or low, one-line reason), Effort (S ≤ 1 person-week, M ≤ 1 person-month, L more), Owner
- Proposal rows go in batches: "yes to R1–R6 as shown?"; a yes decides exactly those IDs; ask one by one only about rows the person rejects or changes
- Draw Value vs effort from the table (BOARD.md); money pits go to Out of scope with a Decided row from the owner
- Done: every row has every cell and is Decided or removed; no proposal mark left in Candidates

## 5. Map dependencies

- Per candidate: the five kinds in METHODS (Identifying Dependencies): what must exist first, from whom, what we must learn first
- Per dependency: owner, need-by date, what happens if it slips (METHODS, Managing Dependencies)
- Before accepting one, ask the reducing questions (METHODS, Reducing Dependencies); a simpler version or a reorder removes the row
- Done: every dependency row complete; none untraced

## 6. Place and fit

- Propose the lanes, recommended order:
  - Now: must-haves, quick wins, and what other items wait on, within capacity
  - Next: big bets that are scoped, ordered
  - Later: themes and bets, no dates
  - an item sits in the same lane as everything it depends on, or a later one; in the same lane, below it
  - an L item is split into M and S items before it enters Now
- Now gets MoSCoW (METHODS): must, should, could; won't goes to Out of scope
- **Capacity check**: sum Now's effort per kind (S = 1, M = 4 person-weeks) against the Capacity frame's budgets; over → show the owner the coulds and the lowest-value items, ask "what comes off?" (METHODS, Capacity vs Ambition); never fit by stretching capacity
- Draw the Roadmap frame with its dependency arrows (BOARD.md)
- Done: every candidate in one lane or Out of scope; Now fits its budgets, or the owner accepted the overrun in a Decided row; no arrow points to an earlier lane

## 7. Review and agree

Run when every step looks Done, or when asked; after pending writes land.

- **Cold read**, one pass: a fresh subagent gets the board and repo read access, nothing else; brief: "from the board alone, say what is built now, next, later and why; list every item you can't explain, every contradiction between board and repo, every dependency in the wrong order, every budget that doesn't add up". Fix facts; decisions → Open with owner, back to the step they belong to
- Agreed when all hold:
  - Open empty: no row with State open
  - every step's Done holds
  - no proposal mark left
  - every Decided row has who and date
  - no unresolved comment, hotspot or human note on the board
- Done: every check passes; the owner confirms → board status Agreed, Decided row

## 8. Update an agreed board

A change arrives: new information, a slip, a new idea, a finished item.

- Name the operation (METHODS, Roadmap Operations): add, update status, reprioritize, move, cut; ask what changed: a reprioritization needs new information
- Between cadence dates, only changes the owner calls urgent; others wait as a Changes row starting `Waiting: ` for the next revisit (METHODS, Avoiding Roadmap Whiplash)
- Run the affected steps 4–6 on the changed items only; every add asks "what comes off?"
- One Changes row per change: what, why, the trade-off, who decided, who must hear it (METHODS, How to Communicate Changes)
- Done: board consistent (step 7's checks on the changed items); Changes row written; board status Agreed

## 9. Write and end

- Each round's answers land in one batched write per BOARD.md (Writes and reads) before the next round starts
- When the person leaves, or nothing on the frontier is theirs; after pending writes land:
  - Open: every item has a named owner and Blocks
  - board status Drafting, or Agreed after step 7
- Tell them:
  - decided this session: count + frame links
  - Open per owner
  - next: `/miro-roadmap <board>` with `<owner>` on `<items>`; or, once Agreed, the next cadence date
- Done: the next session can start from the board alone
