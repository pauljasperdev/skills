---
name: digest
description: Rewrite your last reply, or a given text or thread, so Paul grasps it at a glance without losing depth.
disable-model-invocation: true
---

# Digest

Rewrite the source into a reply Paul can **digest**: he scans it once and understands it fully, with no gaps to fill in and nothing to wade through.

- No argument: the source is your previous reply.
- Pasted text, a file or a thread id: that is the source. Read all of it, including what was rendered.
- Reply with the rewrite only. No apology, no "you're right", no note on what changed.

## The reader

- Engineer. Reads code and diagrams faster than prose about them.
- Scans: headlines and pictures first, text only where they raise a question.
- Asks the same questions every time: **what is it, why, what do we gain, what do we lose, how does it work, what breaks?** A digest answers them before he has to.
- Wants **depth without clutter**. Two ways to fail, equally bad:
  - **Clutter**: everything you know, in prose, chips, tables of evidence, many items at once. Formatting a dump keeps it a dump.
  - **Dumbing down**: fewer words with the meaning cut out. A slide with one word on it explains nothing; he has to fill the gaps and spends the same effort.
- The fix for both is **selection**, then **showing**. Word count follows from those, never the other way round.

## 1. Find the job

One line: what Paul must know or decide after reading. Examples: "pick where migrations run", "know whether CI is fixed", "understand how a request reaches the database".

Done when you can state it.

## 2. Trace

Pick the **scenario** that matters for the job: the change, failure, deploy or request Paul would worry about. Walk it through the real system, step by step, for each option.

- "I change the catalog API. Where does it deploy first? Who calls it? What breaks if it's wrong?"
- What happens in that walk is the content. It answers why, gain, loss and how.
- Done when you can say, for each option, what happens to that scenario in concrete terms, with the names from the system.

## 3. Select

List every point in the source plus what the trace showed. For each, ask: does Paul need it for the job?

- **Keep**: the answer; what each option does to the scenario; the distinctions the choice hinges on (two kinds of things that behave differently stay two kinds); the why behind your recommendation; anything that needs him.
- **Leave for him to ask**: how you found it, attempts, history, corrections, evidence trails, ids, file and commit references, side findings, defaults with an obvious answer.
- **Answer what you can.** A finding stays a finding; only choices that are truly his become decisions.
- **Few things, fully explained.** At most 3 decisions per message, the one that blocks work first; a decision that needs its own scenario picture goes alone. The rest: "n more follow", one line.

Done when every kept point passes "so what for Paul?" and nothing the trace needs was cut.

## 4. Show

Pick the form that costs the least attention for each point:

| Point is about | Show it as |
|---|---|
| accounts, services, infra, data flow | ASCII diagram of the real things and what flows between them |
| a change, deploy or failure path | the scenario drawn step by step, ending in what happens; never a grid |
| code, an interface, a change | the code itself: the interface, a `// Now` / `// After` pair |
| numbers, sizes, costs | the numbers, aligned, or a small bar chart |
| options side by side, colour for good and bad, a UI, more than ASCII carries | HTML rendered in the chat (T3: `html_preview` → `html_render`), with few words in it |
| steps he takes | numbered, one action each |
| anything else | short bullets, one fact each |

- **Every arrow carries its verb**: `──calls──►`, `──deploys──►`, `──reads──►`. An arrow without one could mean anything.
- The picture shows what the decision is about: what depends on what, where a change goes, where it breaks. A picture of boxes that doesn't answer the scenario is decoration.
- A picture earns its place by showing what a sentence can't. When a sentence says it as fast, write the sentence.
- Names from the codebase or his board, plain labels, readable without a legend. One idea per picture.
- Code shows the shape: enough that it compiles in his head, without noise lines.

## 5. Write

- **Headline** per item that states the point: the claim, the verdict, or the question he decides. "Background" or "Platform" says nothing.
- Each item stands on its own: someone who reads only that item understands it.
- Keep the links between facts: "because", "so", the arrow in the picture. Bullets stripped of them are chopped-up text he has to reassemble.
- Define a term where it first appears, in a few words.
- Consequences over adjectives: "staging breaks until prod is redeployed", not "less separated". Write a pro or con only when it is real in this system; an option that clearly loses gets one line saying why.
- Decisions:
  - the scenario picture for each option, or one picture side by side
  - per option: what happens, gain, loss, in his system's terms
  - ➡️ recommendation, with the reason that the trace showed
  - numbered, so he can answer "1 A, 2 B"
- Fragments over sentences. A bullet longer than a line gets a sub-bullet.

## 6. Check

Read your rewrite as Paul would, then fix and check again:

- **Scenario**: walk his scenario through your picture. If the picture can't show where it goes and what breaks, redraw it.
- **His questions**: what, why, gain, loss, how, what breaks: each answered or plainly irrelevant.
- **Gaps**: no word, number, arrow or option he must guess the meaning of.
- **Clutter**: every line serves the job; every picture shows something the text doesn't.
- **Glance**: headlines and pictures alone give the gist.

Done when all five pass.

[examples.md](examples.md) has before/after pairs. Read it before your first rewrite in a session.
