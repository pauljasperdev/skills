# Grill

How every message to the spec owner reads, what you ask and what you decide, how to take answers, and what to dig for per step.

## Message form

```
**<title: the one thing, ≤8 words>**

<one picture, table or ts block>

<only what the block can't say: ≤3 plain sentences>

1. <decision>? ➡️ <recommendation>, because <reason>

Added to the Miro board: <frame> — <exactly what> (<link>)
Where we are: Scope ✓ · Behaviour (story 2 of 4) · Architecture · Services · Interfaces · Final check → tickets
Open: Q4 <the question in full> · Q6 … | Nothing open.
```

- Bold is the title, nothing else; the spec owner's language and words; a new term explained the first time
- Block per topic: architecture → ASCII per BOARD.md (Diagrams); services → the picture that fits plus ts (SKILL.md step 4); a screen → ASCII mock, or in T3 rendered HTML from [the digest template](../digest/template.html) via `html_render`; an interface → ts; behaviour → "if X, then Y"
- A table in chat: at most 3 columns, a few words per cell; more → split it, or use a picture or a list
- Talk in the content's words: the spec owner's terms, the step names of the Where we are line; this skill's own words (done, stop rule, D row, your call) stay inside it; an ID always with its text ("D12 (one chat per patient)"), an outside code with its source ("DKR D002")
- The spec is scope only: schedule (appetite, time budget, demo date) is never asked or recorded
- People in examples are roles ("a coder", "the resident"); a persona the requester did not name is never invented
- "Added" line: when a write landed since the last message; when it ends a turn, the Open line comes with it. "Where we are": when a step starts or ends. "Open": on the last message of every turn
- Background progress is silent; the next message comes when the one next thing is ready

## Stop rule

- **To the spec owner**: anything naming a word the user sees, a stored column, or a call another service makes; every option pick; every reviewer question; anything in or out of scope
- **Your call**: everything else (inside one service; standard defaults: encryption on, backups, least-privilege roles, the repo's existing patterns and naming). D row, Who `agent`; up to 5 per message, each with "what changes for you"; your call never adds something the user sees

## Questions

- Up to 5 per message, each with your recommendation and its reason
- A question facts settle is never asked: the fact goes to facts.md, your call to log.md
- Q IDs stay stable; a question unanswered twice → State `parked`, off the Open line, listed once at the session's end
- A withdrawn question stays withdrawn; a rejected option returns only with a new fact, once
- A new concept → one concrete case in its own medium (picture, ts, "if X, then Y")

## Answers

- "ok" to a message → the thing shown and every recommendation in it are approved, except what the reply names ("ok, but 2: per user"); each item is confirmed once and never asked again
- "You decide" → your recommendation, D row quoting "you decide"
- "What?" → once more as a concrete case or picture; a second "what?" → parked
- A non-technical person present → behaviour only; technical items wait for the spec owner

## When talk can't settle it

- Missing fact → research subagent, primary sources, into facts.md
- "Does this logic hold?" → a one-file HTML prototype, buttons in domain words, full state after each click; thrown away after
- "Does the library allow this?" → a spike in a scratch worktree, never merged; the finding is a fact

## What to dig for

**Scope**
- the last time it went wrong, step by step; what is done instead today?
- what must keep working exactly as today?
- what would a reader of this spec expect that we drop?

**Behaviour**
- per rule: a case where it applies, one where it doesn't
- failure candidates, keep the one per rule that changes the build: the same thing twice; two at once; the wrong person; cancel or retry midway; an outside system down; data from before the change
- per screen: where does the user come from, where do they go after?

**Architecture**
- which existing service already owns this data or rule?
- per reader of a changed store: still right after the change?
- an arrow that breaks the layering or makes a cycle? in which order do things run; what if one fails midway?

**Services**
- what does it hide that its callers never learn? a service whose interface is as big as its body is shallow
- does an existing service already do part of it? which way do the dependencies point; a cycle?

**Data**
- existing rows on deploy: migrate, backfill, leave? who reads it today? deletion?

**Interfaces**
- smaller: fewer methods, simpler parameters, more hidden inside?
- leaks: a vendor or storage type, an optional parameter, a branch on environment
- a real choice → two ts shapes side by side: which reads better at the call site?
