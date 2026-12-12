---
name: digest
description: Raise the signal-to-noise ratio of the current conversation in place, so Paul grasps it at a glance without losing depth.
disable-model-invocation: true
---

# Digest

Raise the **signal-to-noise ratio** of this conversation, in place. Signal is what Paul needs now to understand or decide. Noise is everything else. **Shrink** where the source says more than he needs; **expand** where it is too short or too convoluted to follow. Length is the result, never the goal.

- Source: the conversation's open topic. Work from the full material (the replies, the code, the diff, his questions), never from an earlier digest.
- A text, file or thread given as argument: that is the source, read in full.
- Reply with the digest only. No apology, no note on what changed.
- Keep this standard for every reply after it in this conversation.

## Signal

- **His questions.** Every question or comment he asked gets its own answer, in his order.
- **His confusion.** Where he wrote "what is", "why", "no idea", "I don't get it", the source failed him. Expand there: what it is, why it exists, shown.
- **What he decides**, with the reason behind each recommendation.
- **The artifact that proves it**: the code change, the interface, the diagram of the real wiring.

## Noise

- already decided or already said in this thread
- what he knows: his domain, his own words played back
- how you found it: searches, sources, attempts, history, review rounds
- options nobody would pick; pros and cons that decide nothing
- the same point twice: in text and again in a picture or table

## 1. Understand (in your head)

- List the topics: his questions, plus anything he must decide.
- For each, work out the answer and the one reason behind it. Trace the scenario that matters (a change, a failure, a request) through the real system.
- Done when each topic has an answer you can say in one sentence.

## 2. Show each topic in its best form

One section per topic. Separate topics never share a picture.

| Topic is | Show it as |
|---|---|
| a code change | the diff or a `// Now` / `// After` pair, trimmed to the lines that matter |
| an interface, a type, a config | the code itself |
| wiring: infra, CI jobs, services, data flow | ASCII diagram of the real things; `today` / `proposed` side by side when it changes |
| what something is | one line: what it does, why it exists; plus its code or its place in a diagram |
| a comparison | a small table, a few words per cell |
| numbers | aligned numbers or a small bar chart |
| more than ASCII carries, or good/bad in colour | HTML rendered in the chat (T3: `html_preview` → `html_render`), few words in it |

- Every arrow carries its verb: `──calls──►`, `──deploys──►`.
- Real names, plain labels, readable without a legend.
- The picture or code carries the explanation; text adds only what they can't show.

## 3. Write

```
**<the overall answer, one line>**

### <his question, in his words>
<answer, one line>
<the code, diff or diagram>

### …

1. <decision>? ➡️ <recommendation>, because <reason>
```

- Section headline: his question, or the claim that answers it.
- Bullets of short fragments; one fact each.
- At most 3 decisions; the rest wait ("2 more follow").

## 4. Check

- **Questions**: every one he asked is answered in its own section.
- **Confusion**: every spot he didn't understand is now explained and shown.
- **Noise**: every line is new and needed now.
- **Glance**: headlines plus pictures give the gist.
- **Gaps**: no word, arrow, name or option he must guess the meaning of.

Done when all five pass.

[examples.md](examples.md) has before/after pairs. Read it before your first digest in a session.
