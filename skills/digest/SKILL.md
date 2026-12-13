---
name: digest
description: Rewrite the current conversation as the few headlines Paul needs to understand and decide, each with its proof, and nothing else.
disable-model-invocation: true
---

# Digest

A digest is **the few headlines Paul needs to understand and decide**. Each headline stands alone; under it sits nothing, or the one artifact that proves it. Everything else is noise, however true.

- Source: the conversation's open topic. Work from the full material (the replies, the code, the diff, his questions), never from an earlier digest.
- A text, file or thread given as argument: that is the source, read in full.
- Reply with the digest only. No apology, no note on what changed.
- Keep this standard for every reply after it in this conversation.
- "Cluttered", "too long", "don't get it" from him: fewer headlines, sharper headlines. Never a stub that drops the answer.

## The headline

One line, bold, a full claim he can act on without reading anything else.

| Label (not a headline) | Headline |
|---|---|
| Rotation | **A changed value reaches running functions only when AWS replaces them** |
| Option B | **Run migrations in the pipeline: a failed one stops the deploy, not the app** |
| Why step 3 first | **Set all values before anyone logs in, or the queue functions stay broken** |

## What gets a headline

- the answer to each question he asked, in his order
- each step of a process he asked about
- each decision he makes now, at most 3: `1. <decision>? ➡️ <recommendation>, because <reason>`

Nothing else gets one: no context, background, caveats, related facts, open gaps, future work, earlier open items. They wait until he asks.

## Under a headline

Nothing, or the one artifact the headline can't stand without:

| Headline is about | Artifact |
|---|---|
| a command he runs | the command |
| a code change | the diff, trimmed to the lines that matter |
| an interface, a type, a config | the code itself |
| wiring that changes, or a failure path | a flow: today / proposed, or the path with ✓ / ✗ |
| a comparison he decides on | a small table, a few words per cell |

Never text under a headline: no sub-bullets, descriptions, notes, parentheses, `⚠️` lines. A fact worth a line is a headline or it goes.

Pictures:
- Every arrow carries its verb: `calls`, `deploys`, `emits`.
- At most 5 boxes in a row; one marked box: what the picture is about, or what breaks.
- Real names, plain labels, readable without a legend.

## Steps

1. **Understand, in your head.** Work out each answer and the one reason behind it; trace the scenario that matters through the real system.
2. **Write the headlines.** Done when each question has its answer headline and each decision its line.
3. **Attach artifacts** only where a headline can't stand without one.
4. **Cut.** Delete every line he didn't ask for and doesn't decide on. Delete every line that explains another line.
5. **Render.**
   - In T3 (`html_render` available) and a headline carries a flow or diff: copy [template.html](template.html) to the scratchpad, one `.topic` per headline with its artifact, `html_preview`, fix what wraps, `html_render` with its `contentHeight`. The chat reply under it: the decisions.
   - Otherwise markdown in chat; flows as ASCII (`──calls──►`).

## Check

- **Headlines**: reading only the bold lines, he understands and can decide.
- **Nothing else**: no line in the digest is neither a headline, an artifact nor a decision.
- **Questions**: every question he asked has its headline.

Done when all three pass.

[examples.md](examples.md) has before/after pairs. Read it before your first digest in a session.
