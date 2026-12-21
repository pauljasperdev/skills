---
name: build
description: Implement, then improve, in one run; on an issue, ship it as a PR.
disable-model-invocation: true
metadata:
  opencode/autoinvoke: "false"
---

# Build

Two passes in one run: `implement` builds, `improve` takes the second pass; on an issue, a PR ships it. Both are sibling skills; missing → report the missing dependency and stop.

## 1. Implement

- Follow [implement](../implement/SKILL.md) in full, including its Review
- Stopped on a question or blocked → on an issue, Ship's first bullet; give implement's Report and stop; improve waits for the answer
- Done: implement's Report written

## 2. Improve

- Only now read [improve](../improve/SKILL.md); follow it in full over the implementation just built

## 3. Ship

Only on an issue: a number given (`/build 12`) or the branch `<prefix>/<N>-<slug>`. Without an issue, stop after Improve.

- Stopped in a pass on a question or a gap → comment the question on the issue, then do what the issue says for that case (a spec issue: Status Backlog); no PR
- Ship only when both passes are done, checks pass and the last review came back clean
- Commit on the issue branch in the repo's commit style; push
- PR to the default branch, title the issue title; body:
  - what changed, ≤5 lines
  - `Closes #<N>`
  - each example from the issue's Behaviour list (E IDs) with the test that covers it
  - how it was verified; open questions, if any
- Status → In Review: the issue tracking in the repo's docs, else [issue2thread](../issue2thread/SKILL.md)'s Issue tracking; re-read to verify
- In T3: link the PR to this thread
- Done: the PR is open, Status In Review verified, the PR linked

## 4. After the PR

Later turns in this thread, once the PR is open. When a review bot (the factory) reviews the PR, it owns review, its fixes and the merge.

- Never answer or resolve the bot's threads, post `/review`, push fixes for its findings, or enable auto-merge
- Asked whether to merge or what the PR waits on → read its state (the factory MCP's `pull_request`, else `gh pr view` with labels, checks and open threads) and answer in one line: what it waits on, who acts next
- A change the user asks for → commit and push it at once, so the bot never reviews a stale design
- A request outside the issue → file it as a new issue and link it; never a commit on this branch

## Report

One report per [digest](../digest/SKILL.md) covering both passes, and the PR link when shipped.
