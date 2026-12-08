---
name: build
description: Implement, then improve, in one run.
disable-model-invocation: true
metadata:
  opencode/autoinvoke: "false"
---

# Build

Two passes in one run: `implement` builds, `improve` takes the second pass. Both are sibling skills; missing → report the missing dependency and stop.

## 1. Implement

- Follow [implement](../implement/SKILL.md) in full, including its Review
- Stopped on a question or blocked → give implement's Report and stop; improve waits for the answer
- Done: implement's Review clean

## 2. Improve

- Only now read [improve](../improve/SKILL.md); follow it in full over the implementation just built

## Report

One report for both passes:

- **Verdict** first: done and verified, or what is unverified, unreviewed, or blocked; whether anything needs the user. Unverified ≠ done.
- **Show** the delivered behavior after both passes, in the form quickest to grasp: a before/after flow, a tree, the code's final shape inline, a rendered UI; diff size before → after improve. Plain words.
- **Decisions** last, numbered, each with your recommendation: open questions, improve's proposed cuts.
- Checks, applied cuts, and review details when the user asks.
