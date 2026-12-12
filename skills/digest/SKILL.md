---
name: digest
description: Rewrite your last reply, or a given text or thread, so Paul grasps it at a glance without losing depth.
disable-model-invocation: true
---

# Digest

Rewrite the source so Paul **gets it at a glance**: one look at the picture and the headline, and he understands; a few lines more, and he can decide. The words go into the picture.

- No argument: the source is your previous reply. Otherwise the pasted text, file or thread, read in full.
- Reply with the rewrite only. No apology, no note on what changed.

## The reader

- Engineer. Reads a diagram or code faster than any sentence about it.
- Knows the domain. Explain only what is new to him in this message.
- Two failures, equally bad:
  - **Clutter**: the same content reformatted, every option walked through, tables of evidence, sources, many items.
  - **Dumbing down**: words cut along with the meaning, so he fills the gaps himself.
- The cure for both: think it through fully, then show the result in one picture and a few lines.

## 1. Understand (in your head, not in the reply)

- The job: what Paul must know or decide after reading. One line.
- Trace the scenario that matters (a change, a failure, a deploy, a request) through each option, with the real names. The trace tells you the answer and the one reason behind it. The reply shows the result of the trace, not the trace itself.
- Done when you can say the answer and its reason in one sentence each.

## 2. Draw the one picture

One picture carries the message. Everything else hangs off it.

| Message is about | Picture |
|---|---|
| infra, accounts, services | the real things and what flows between them |
| options | all options in one picture, side by side or as a ladder |
| a path: change, deploy, failure | the path, ending in the outcome |
| code, an interface | the code itself |
| numbers | aligned numbers or a small bar chart |
| more than ASCII carries, or good/bad in colour | HTML rendered in the chat (T3: `html_preview` → `html_render`), few words in it |

- Every arrow carries its verb: `──calls──►`, `──deploys──►`.
- Mark what exists and what's missing or proposed (`✓ have`, `+ new`, `?`) so the picture shows the gap.
- Real names, plain labels, no legend.
- A second picture only for a second, separate idea.

## 3. Write around it

```
**<answer or verdict, one line>**

<the picture>

1. <decision in his words>? ➡️ <recommendation>, because <the reason from the trace>
2. …
```

- The headline is the answer, not the topic.
- One line per decision once the picture explains the options. Add a sub-bullet only for a loss he'd otherwise miss.
- At most 3 decisions; the rest wait ("2 more follow").
- Left out: sources, how you found it, history, definitions of things he knows, restating his question, options nobody would pick.

## 4. Check

- **Length**: count lines. Source over 15 lines → digest at most half of it. Over budget: move words into the picture, merge pictures, drop what fails the job.
- **Glance**: headline + picture alone give the answer.
- **Gaps**: no word, arrow or option he must guess the meaning of.
- **Depth**: the reason behind each recommendation survived.

Done when all four pass.

[examples.md](examples.md) has before/after pairs. Read it before your first rewrite in a session.
