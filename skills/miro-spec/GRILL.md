# Grill per part

What to ask per board part; numbers follow SKILL.md step 3, which holds the Done criteria; what a good row looks like: BOARD.md's Example column. Bullets are questions; **Good** is a good answer. Recommend an answer with every question (`$grilling`); for non-technical people make each question a scenario with invented names and values.

## 1. Problem

Jobs-to-be-done; Shape Up's problem; Domain Storytelling's as-is story: today, from the user's side, before any solution.

- walk me through the last time this happened, step by step (→ Today flow); then "is this what happens today?" on the drawn flow
- who suffers: the user, the patient, the clinic?
- how often? what does it cost? why now? (ask; not required for Done)
- what do they do instead today (the workaround)?
- arrives with a solution → "what goes wrong today without it?"

## 2. Today map

C4 container and component levels, as the repo has them; facts, the technical person confirms.

- per store: "who else writes this?" (jobs, AI, imports, migrations, admin tools)
- per store: "where does it leave the app?" (clipboard, export, print, email, other systems)
- who reads it, and what breaks for them if it changes?
- Data anatomy: is this a real record's shape? which statuses exist, who may fire each transition, which writers run in which status?
- anything on this map that isn't true today?

## 3. Outcome

Amazon's working backwards; Shape Up's shaping and appetite.

- **Good**: a result, never the mechanism: "Lenz finds Kim's open letter in his own list", not "a takeover table"; and what must keep working: "Letters nobody takes over stay with their author, as today."
- **Shapes** (SKILL.md step 3): pitched "Kim hands her letters over before leave; Lenz accepts" (4 new, 3 changed, ~5 days) beside simplest "Übernehmen on an absent colleague's open letter" (1 new, 2 changed, ~1 day)
- which shape? what does the simplest leave out that someone would miss?
- what does a user see or do differently? how will we notice it worked?
- what must keep working exactly as today?
- **appetite**: days or weeks? what would we drop to stay inside it (Cuts, SKILL.md step 3)? none given → the gate asks the spec owner
- privacy, speed, language, devices: anything a user would complain about if slow, visible to the wrong person, or untranslated?

## 4. Target flow

Domain Storytelling's to-be story, Today flow's names.

- "is this what you'd see and do?" on the drawn flow
- which step is new, which is gone, which changes hands?
- who learns about the change, and how: a list, a notification, nothing?

## 5. Change map

The Today map copied and marked (BOARD.md, Maps); the Design index.

- which existing node already owns this data or rule? (subagents answer from the repo; the human confirms the owner)
- does this need a new module, or is there a home already? why?
- per writer and reader of a changed store: "the nightly export reads the author: still right after a takeover?"
- does any arrow break the repo's layering or create a cycle?
- must code move first (`moves` arrow, a prefactor), behaviour unchanged?
- per hotspot: what goes wrong here, and who decides?
- **Runtime**: in which order? what if two run at once, or one fails midway?
- **Deployment**: which process, queue, schedule or secret is new? what runs where?
- **Stages**: what ships in each stage? what keeps working? how do we roll back?

## 6. Users

- **Good**: machines count: "nightly export job: reads the author; must not break on a changed one"
- who touches this, by role? who must not see or do it?
- anyone acting for someone else (deputy, admin)?
- which machines act: scheduled jobs, external systems, imports?

## 7. User stories

User story mapping along the Target flow: the journey left to right, stories under each step; the first thin path is the walking skeleton.

- what does each user do first, next, last?
- what happens after the happy path: undo, correct, resubmit, cancel?
- who sets this up or cleans it up (admin, deletion, offboarding)?
- which story is the thinnest one that already helps someone?

## 8. Examples

Example mapping: per story its **rules**, per rule its **examples**; every unanswered question → Open. Examples become test expectations: concrete values, observable then.

- happy path, per rule: "give me a case where this applies, and one where it doesn't"
- **Edge list**: you draft each story's edge and failure examples from it (SKILL.md step 3):
  - empty, one, many, the maximum
  - the same thing twice: duplicate, double click, resubmit
  - two people at once on the same item
  - wrong person: role without permission, deactivated user, other department
  - cancel, undo, retry midway
  - an outside system slow, down, or answering garbage
  - data from before the change: existing records, old statuses
  - time: before or after a deadline, across midnight, time zones
  - unusual input: long text, umlauts, special characters, other language
- failure examples: what does the user see, and what can they do next?

## 9. Pictures

- "is this what you'd see?" pointing at the drawing
- where does the user come from, where do they go after?
- what does the screen show while waiting, when empty, when it fails?
- UI feature, screen anatomy: which region of today's screen changes, and which component draws it?

## 10. Terms

Ubiquitous language: one name per concept, on the board, in the UI and in code.

- a word conflicts with the repo glossary → "the glossary says X, you mean Y; which?"
- a fuzzy word → propose a precise one: "by 'account', the clinic or the user's login?"
- two words for one thing → pick one, list the other under Avoid
- a scenario that tests the edge between two terms

## 11. Out of scope

Shape Up's no-gos.

- "a user will expect X too: in or out?" for every adjacent idea raised
- what did we cut to fit the appetite?
- what stays exactly as it is?

## 12. Interfaces

Code in the repo's language and idiom: services, methods, errors, data shapes; one per new or changed Change map arrow.

- per new or changed arrow: which call, event or action carries it?
- per example: which arrow does its "when" cross? which error is its failure?
- can the interface be smaller: fewer methods, simpler parameters, more hidden inside? (`$codebase-design`)
- does a storage, vendor or internal type leak across?
- existing interface to extend instead of a new one?
- a real choice → two shapes side by side; which reads better at the call site?

## 13. Data

- which store on the Change map changes, and who owns it?
- what happens to existing rows on deploy: migrate, backfill, leave?
- who may read it? retention, deletion, export, audit?
- which statuses and transitions are legal? Data anatomy's state machine, marked like the Change map

## 14. Seams to test

Existing seams first, as high as possible, as few as possible; a seam sits on an arrow.

- which existing tests already cross this arrow? (subagents find prior art, by test name)
- can one seam cover all examples of a story?
- what must be faked at the seam, and is there already a fake?

## 15. Risks

Shape Up's rabbit holes; design docs' cross-cutting concerns.

- **Good**: a risk ends in a decision, not a worry: "Kim edits while Lenz takes over. Accept: Kim's next save is refused, Anna Roth, 2026-12-15."
- where could the build stall: unknown library behaviour, performance at the largest real size, live data migration?
- security and privacy: who could see what they shouldn't?
- rollout: all at once or behind a flag? what if we must roll back?
- what will an implementer most likely get wrong here?
