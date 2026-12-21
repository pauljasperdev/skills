---
name: miro-roadmap
description: Interview the people who decide, then write a Now / Next / Later technical roadmap onto one Miro board once per phase, and keep it current as priorities change.
disable-model-invocation: true
---

# Miro Roadmap

The Miro board **is** the roadmap: what gets built, in which order, and why. You find facts and propose; humans decide. The interview runs on the **log**; the Miro board is written once at the end of each phase. Bar: anyone reading the Miro board alone can say what is built now, what comes next, what waits, what is out, and why.

**After a context compaction**: re-read this file and BOARD.md, then log.md; say in one line which step you are in before the next action. The log and the Miro board are the state; a rule carried in the summary never overrides this file.

- Miro board contract: layout, readability, IDs, marks, frames, Miro calls → [BOARD.md](BOARD.md)
- The methods, Anthropic's text unchanged: formats, MoSCoW, value vs effort, dependencies, capacity, changes → [METHODS.md](METHODS.md)

## Who supplies what

| Kind | Who | Recorded as |
|---|---|---|
| **Decision** | a human, answering one specific question or shown item | log D row: ID, decision, who, date, quote |
| **Fact** | you, via subagents: repo, tracker, docs | facts.md line with its source; on the Miro board only as Today's content |
| **Proposal** | you, subagents, unsigned async input | Proposal mark (BOARD.md) until a human accepts it |
| **Question** | every question you ask | log Q row: question, owner (a named person), Blocks; answered → the D row cites it; open at phase end → Open |

- The roadmap owner decides lanes, order and cuts; the technical person decides effort and dependencies; value is the owner's unless they name someone
- A stated human rule ("health never drops below 20%") → D row in their words; a conflict with it is your planning problem inside the rule, asked at most once
- "X handles it" → D row `<topic>: X handles`; never asked again
- A no → D row `Rejected: <what>, because <why>`; every subagent brief carries all Rejected rows
- A change that contradicts a D row → ask its author once, both texts shown; yes → new row `Replaces: D3`

## Messages

- Every message reads per [digest](../digest/SKILL.md); a decision table is its picture, "yes to R1–R6 as shown?" its decision
- "Miro board" or "GitHub Project", never bare "board"; the language of the person present, plain words
- Background work: one message when all of it is back; nothing per subagent, nothing mid-round
- ≤8 questions per message, one decision table per message; each question carries what is decided and your recommended answer; the Miro board link is extra
- Question IDs are the log's Q IDs, stable; every ID with its text: "R3 (letters reach the GP the day the patient leaves)"
- A new concept → one concrete case: a lane sketch (ASCII in a code block) or a scenario with invented names; "what?" once → re-ask as a picture; twice → Open, owner the person who can decide it
- "Yes" to a question → its recommended answer, as worded, is decided; "yes to R1–R6 as shown?" decides exactly those IDs
- A bare "ok" to several questions, "looks good" to a summary or a frame → decides nothing; ask per item ("1 ok, 2 no: …"); "you decide" → show your concrete proposal, ask "yes to this?"
- **Non-technical** owner: items in their words, what users or the team get; effort and dependencies → Open, owner the technical person
- **Several people**: attribute each answer to its speaker; disagreement → Open, owner the one who decides

## Phase end

Steps 3, 5 and 6 end the same way: one agent writes that step's frames plus the log rows so far to the Miro board, in the background, per BOARD.md (Writes and reads); each changed frame read back per BOARD.md (Before a link); then one message: frame links, what was decided, the next step.

## 1. Open the Miro board

- Link given → **resume**: full read per BOARD.md (Read); every comment, hotspot and note per BOARD.md (Async input); board status Agreed and the user brings a change → step 8; else continue at the first step not Done
- Else **new**: create per BOARD.md (Create); only the Header frame now: title, board status Drafting, as of today, repos, the rest `to ask`; other frames come with their content
- Log folder `~/.miro-roadmap/<board id>/`: `log.md`, `facts.md`, `board-ids.json`, `miro-notes.md`; it outlives compaction, reboots and worktrees
- Resources (plans, issues, docs, notes): read; listed in facts.md; their content is proposals until a human confirms it
- Done: Miro board open, header current, log folder exists, Open read

## 2. Find today's facts

- Subagents (`$subagents`), in parallel, in the background, before the first round:
  - **repo**: its main areas; hotspots (files with the most churn in the last 6 months, `git log`); TODO/FIXME clusters; dependencies a major version or more behind; slow or flaky tests; what `AGENTS.md` and docs call fragile
  - **tracker**: open issues, milestones and work in progress (`gh`), grouped by area; the oldest open bugs
  - **plans**: roadmap, ADR and design docs in the repo; the resources from step 1
  - **constraints**: dates, contracts, regulations, deprecations (runtime, library, API end of life) the repo or docs name
- Each finding: one line in facts.md with its source (`path`, issue link, doc), blockers on top; memory and nearby code are leads
- Each pain or gap that could become work: a Proposal R row in the log, citing its fact
- Done: facts.md filled with sources; every Proposal row traces to a fact

## 3. Frame the roadmap

`$grilling` runs the rounds from here under Messages; each answer lands in log.md the moment it is given. Round 1 is content: the goal.

- **People**: owner, who else must agree, the technical person; from context, as one veto line in the first message ("Anna Roth decides, Jan Weber estimates. Change any?")
- **Goal**: what this roadmap is for, in one line: decide what we build and when, for whom (team, leadership, customers)
- **Horizons and cadence**: Now, Next, Later with dates from today; recommend Now = the next 6 weeks, Next = 6 weeks to 3 months, Later = 3 to 12 months, and a monthly revisit
- **Grouping**: 2–4 themes, each with why it matters (METHODS, Quarterly Themes), plus Technical health; OKR-aligned only when the team already sets OKRs (METHODS), and then Key Results replace themes
- **Capacity**: engineers, the Now window, known overhead (on-call, holidays, other projects); the split, recommend 70 / 20 / 10 (METHODS, Capacity Planning)
- Phase end: Header, Today, Themes, Capacity
- Done: each a D row; header complete; Today, Themes and Capacity on the Miro board

## 4. Grill the candidates

Every candidate is an outcome, never a feature or mechanism: "Letters reach the GP the day the patient leaves", not "a fax queue". People arrive with solutions; record the solution as a proposal and ask what goes wrong today without it.

- Ask the owner for items the facts don't show: what users ask for, what hurts the team, what leadership expects
- Per row: Item (the outcome), Problem (today, citing a fact), Theme, Kind (feature or health), Value (high or low, one-line reason), Effort (S ≤ 1 person-week, M ≤ 1 person-month, L more), Owner
- Proposal rows go as one decision table, ≤8 rows, each in full: "yes to R1–R6 as shown?"; ask one by one only about rows the person rejects or changes
- Money pits (low value, M or L) go to Out of scope with a D row from the owner
- Done: every row has every cell and is decided or removed in the log

## 5. Map dependencies

- Per candidate: the five kinds in METHODS (Identifying Dependencies): what must exist first, from whom, what we must learn first
- Per dependency: owner, need-by date, what happens if it slips (METHODS, Managing Dependencies)
- Before accepting one, ask the reducing questions (METHODS, Reducing Dependencies); a simpler version or a reorder removes the row
- Phase end: Candidates, Value vs effort, Dependencies, Out of scope
- Done: every dependency row complete; none untraced; all on the Miro board

## 6. Place and fit

- Propose the lanes, recommended order:
  - Now: must-haves, quick wins, and what other items wait on, within capacity
  - Next: big bets that are scoped, ordered; Later: themes and bets, no dates
  - an item sits in the same lane as everything it depends on, or a later one; in the same lane, below it
  - an L item is split into M and S items before it enters Now
- Now gets MoSCoW (METHODS): must, should, could; won't goes to Out of scope
- **Capacity check**: sum Now's effort per kind (S = 1, M = 4 person-weeks) against the Capacity budgets; over → show the owner the coulds and the lowest-value items, ask "what comes off?" (METHODS, Capacity vs Ambition); never fit by stretching capacity
- Phase end: Roadmap with its dependency arrows, Capacity (Now's load, verdict), the changed Candidates and Out of scope rows
- Done: every candidate in one lane or Out of scope; Now fits its budgets, or the owner accepted the overrun in a D row; no arrow points to an earlier lane; all on the Miro board

## 7. Review and agree

Run when every step looks Done, or when asked; after pending writes land.

- **Cold read**, one pass: a fresh subagent gets the Miro board and repo read access, nothing else; brief: "from the Miro board alone, say what is built now, next, later and why; list every item you can't explain, every contradiction between Miro board and repo, every dependency in the wrong order, every budget that doesn't add up". Fix facts; decisions → Open with owner, back to the step they belong to
- Agreed when all hold:
  - the log flushed (every log row on Decided or Open, counts match); Open empty: no row with State open
  - every step's Done holds; no proposal mark left; every Decided row has who and date
  - no unresolved comment, hotspot or human note on the Miro board
- Done: every check passes; the owner confirms → board status Agreed, D row

## 8. Update an agreed Miro board

A change arrives: new information, a slip, a new idea, a finished item.

- Name the operation (METHODS, Roadmap Operations): add, update status, reprioritize, move, cut; ask what changed: a reprioritization needs new information
- Between cadence dates, only changes the owner calls urgent; others wait as a Changes row starting `Waiting: ` for the next revisit (METHODS, Avoiding Roadmap Whiplash)
- Run the affected steps 4–6 on the changed items only; every add asks "what comes off?"
- One Changes row per change: what, why, the trade-off, who decided, who must hear it (METHODS, How to Communicate Changes); the changed frames and Changes rows in one write, read back per BOARD.md (Before a link)
- Done: Miro board consistent (step 7's checks on the changed items); board status Agreed

## End the session

When the person leaves, or nothing on the frontier is theirs; after pending writes land:

- Mid-step: log.md stays the record; only Open rows for other owners go to the Miro board now
- miro-notes.md merged into BOARD.md (Mechanics, marked verified); tell the user BOARD.md changed
- Tell them: decided this session (count, frame links); Open per owner; next: `/miro-roadmap <board>` with `<owner>` on `<items>`, or, once Agreed, the next cadence date
- Done: the next session can start from the Miro board and the log folder alone
