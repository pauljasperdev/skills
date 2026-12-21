---
name: digest
description: Rewrite the current conversation down to the critical information, shown instead of described, so Paul grasps it in one look. Every skill's report to Paul reads this way.
disable-model-invocation: true
---

# Digest

**Less information, more critical information.** A digest is made by choosing facts, not by formatting them. The same facts in bold, in bullets or in boxes are the same wall of text.

- Source: the open topic, from the full material (replies, code, diff, his questions), never from an earlier digest. A file, text or thread given as argument is the source instead.
- Reply with the digest only. Keep this standard for the rest of the conversation.
- **A skill's report**: a skill that reports per this file names what goes in; this file decides how it reads. Its result is the source, and Paul is whoever it reports to.

## 1. Choose

Name what Paul is trying to do right now: decide something, do something, or understand something. Then test every fact:

> If he never read this, would he decide, do or understand it wrong?

No → delete it. Most true, correct, hard-won facts fail: what you did and how, what passed, what stays the same, edge cases, settings, sources, what comes later.

Done when you can say the **one thing** he must know in a short sentence, and the two or three facts it rests on.

## 2. Start where he is

He reads only this message. Use the words he used; say what a new thing is the first time it appears. Use one concrete case (this patient, this login, this command) instead of the general rule.

Short and unclear is as bad as long: cut facts, never the words that make a fact understandable.

## 3. Show the one thing

| He wants to | Show |
|---|---|
| decide | what happens with each choice, in one concrete case |
| do it | the numbered steps with the commands |
| judge code | the diff or the interface, only the lines that matter |
| see how it connects | one flow: real names, a verb on every arrow, at most 5 boxes |
| understand something new | a walkthrough: one case, one new idea per step, starting from what he knows |

In T3 (`html_render` available):
- flow, diff, comparison: copy [template.html](template.html)
- walkthrough: copy [walk.html](walk.html), a click-through

Look at it with `html_preview` before `html_render`; add `class="all"` to the `<body>` of a walkthrough to see every step at once, and remove it again. Elsewhere: ASCII and code blocks.

He wants to understand and decide: show the understanding, put the decision in the chat.

## 4. Write

```
**<title: the one thing, at most 8 words>**

<the picture, code or steps>

<only what the picture can't say: at most 3 plain sentences, 15 words each>

1. <decision>? ➡️ <recommendation>, because <reason>
```

- **Bold is the title, nothing else.** Several separate questions from him: one such block each.
- **A decision is something only he can settle**, because both answers are reasonable. None to make: no list. An obvious next step that needs his go (commit, push, deploy) is one plain line: `Next: merge dev into the PR. Go?`
- With a page, the title and picture live in the page. The chat holds only what the page can't say, the decision and the `Next:` line.
- He asked for something that can't work: one sentence says so, with what does it instead.

## 5. Check

Read it as Paul, cold:

- **Critical**: take any sentence out; he'd miss it. Otherwise it stays out.
- **Clear**: he needs nothing above this message to follow it.
- **Shown**: cover the text; the picture, code or steps still carry the one thing.

[examples.md](examples.md) shows real failures and their fix. Read it before your first digest in a session.
