# Grill

How every message to the human reads, then what to ask per part (SKILL.md's parts table holds the Done criteria). Recommend an answer with every question (`$grilling`).

## Messages

- "Miro board" or "GitHub Project", never bare "board"
- Background work: one message when all of it is back; nothing per subagent, nothing mid-round
- ≤8 questions per message, one decision table per message
- Question IDs are the log's Q IDs: stable, never renumbered; a re-asked question keeps its ID
- Every ID with its text: "D12 (one `production` environment)"
- The language of the person present; plain words

## Questions

- Round 1 is content: the Problem. People, parent and milestone come from context (SKILL.md step 0); a Miro display name only for someone else who will leave notes
- Each question: the item, your recommended answer, what it unblocks toward the Goal or appetite. Unblocks nothing → an Out of scope row
- Standard defaults (infra: encryption on, backups, least-privilege roles, the existing region and naming; any: the repo's existing pattern) → agent rows listed for veto. Ask only when both answers are reasonable, or the choice costs money or exposure
- A new concept → one concrete case in its own medium: architecture → a drawing (ASCII in a code block), interface → ts only, behaviour → a scenario with invented names or a given/when/then table
- Edges: ≤2–3 per story or stage, only those that change the build; each Given checked reachable (SKILL.md step 3) before it is shown

## Answers

- "Yes" or "ok" to one item → its recommended answer, as worded, is decided
- A bare "ok" to several items, "looks good" to a frame or summary → decides nothing; ask per item ("1 ok, 2 no: …")
- "You decide" → your concrete proposal, "yes to this?"
- "What?" once → re-ask as a picture; twice → decide under the stop rule, agent row for veto; the shape pick always waits for a human
- A non-technical yes to a technical item, or a technical yes to behaviour they may not decide → Open row, the right owner

## Audience

- **Non-technical**: behaviour parts only, ≤5 per message; what they see, click, read, receive, in the product's UI words; every question a scenario ("Dr. Lenz opens Dr. Kim's open letter while Kim is on leave. What should he be able to do?"); a technical question → Open, owner a technical person
- **Technical**: design parts and behaviour they may decide; the repo's existing pattern first, its `path:line` in the message, never on the Miro board
- **Several people**: each answer attributed; disagreement → Open, owner the one who decides

## When talk can't settle it

- Missing fact → research subagent, primary sources, into facts.md
- "How should it look?" → two or three mockups side by side in Pictures; the human picks
- "Does this logic hold?" → a one-file HTML prototype, buttons in domain words, full state after each click; linked, thrown away after
- "Does the library allow this?" → a spike in a scratch worktree, never merged; the finding is a fact

## Per part

**Problem** (jobs to be done, Shape Up's problem)
- walk me through the last time this happened, step by step; what do you do instead today?
- infra: what can't you do today, and what does that block?
- arrives with a solution → "what goes wrong today without it?"

**Goal** (working backwards, appetite)
- **Good**: a result: "Lenz finds Kim's open letter in his own list", not "a takeover table"; "staging runs rc.4 one click after tagging", not "a staging workflow"
- what must keep working exactly as today?
- appetite: days or weeks? what goes first if it doesn't fit?

**Shape**
- feature: pitched "Kim hands her letters over before leave" (4 new, 3 changed, ~5 days) beside simplest "Übernehmen on an absent colleague's open letter" (1 new, 2 changed, ~1 day); what does the simplest leave out that someone would miss?
- infra: topologies side by side: one build promoted through environments vs one build per environment; one account per clinic vs shared; what runs where, who deploys what

**Today** (C4 container and component levels)
- per store: who else writes it (jobs, AI, imports, admin tools)? where does it leave the app (export, print, email, other systems)?
- anything on this map that isn't true today?

**Change**
- which existing node already owns this data or rule? new module, or a home already?
- per reader of a changed store: still right after the change?
- does an arrow break the layering or create a cycle? must code move first (`moves`, a prefactor)?
- feature runtime: in which order? two at once? one fails midway?
- infra Deployment: which process, queue, schedule, secret, role is new? what runs in which environment?

**Stories** (story mapping along the Target flow)
- what does each role do first, next, last? which machines act: jobs, imports, outside systems?
- what after the happy path: undo, correct, cancel? who sets it up or cleans it up?

**Examples and Checks** (example mapping)
- happy path per rule: "a case where this applies, and one where it doesn't"
- edges, pick the ≤2–3 that change the build: the same thing twice; two at once; the wrong person; cancel or retry midway; an outside system down; data from before the change; a deadline or midnight
- infra checks: after this stage, what can someone run and see? what if a deploy fails midway: what runs then?

**Stages** (infra)
- what ships first and works alone? what keeps working during it? how do we roll back?

**Pictures** (feature)
- "is this what you'd see?" on the drawing; where do they come from, where do they go after?
- waiting, empty, failed: what shows?

**Interfaces**
- per new or changed arrow: which call, event or action carries it? per failure: which named error?
- smaller: fewer methods, simpler parameters, more hidden inside? a vendor or storage type leaking?
- a real choice → two ts shapes side by side; which reads better at the call site?

**Data**
- what happens to existing rows on deploy: migrate, backfill, leave? who may read it? deletion?

**Terms**
- a word against the glossary → "the glossary says X, you mean Y; which?"; two words for one thing → one, the other under Avoid
