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
- Done: implement's Report written

## 2. Improve

- Only now read [improve](../improve/SKILL.md); follow it in full over the implementation just built

## Report

One screen:

- implement's Report
- improve's Report
