---
name: build
description: Implement, then improve, in one run; on an issue, ship it as a PR.
disable-model-invocation: true
metadata:
  opencode/autoinvoke: "false"
---

# Build

Two passes in one run: `implement` builds, `improve` takes the second pass; on an issue, a PR ships it. Both are sibling skills; missing → report the missing dependency and stop.

## Finalize

The user's next step is reading the finished work. This section wins wherever `implement` or `improve` says ask, propose, hint, or list an open question.

- Every open choice is yours: take what serves the request's outcome with the least machinery, then build it in this run
- Outcomes, exclusions and interfaces the request states are fixed. A mechanism it states gives way to a valid finding or a smaller equivalent: change it and record the choice
- A review finding or cut → apply it when valid and inside the request; else reject it with the reason. No third state
- "Better as a follow-up" inside the request = unfinished work: do it now
- A check you can run → run it before you report
- Record a choice only when the user could reasonably have wanted the other way: what you chose and why, one line, as a fact
- **Blocked** is only: access or a secret you can't get, an irreversible or destructive step nobody authorized, a requirement whose readings contradict and would ship different products, or a stop the issue itself names. Finish everything that doesn't depend on it first

## 1. Implement

- Follow [implement](../implement/SKILL.md) in full, including its Review
- Blocked → on an issue, Ship's first bullet; give implement's Report and stop
- Done: requested behavior built and verified, every review finding applied or rejected

## 2. Improve

- Only now read [improve](../improve/SKILL.md); follow it in full over the implementation just built
- Done: every cut candidate and review finding applied or rejected

## 3. Ship

Only on an issue: a number given (`/build 12`) or the branch `<prefix>/<N>-<slug>`. Without an issue, stop after Improve.

- Blocked → comment on the issue what is missing and who can give it, end the run; no PR
- Ship only when both passes are done, checks pass and no valid finding is left unfixed
- Commit on the issue branch in the repo's commit style; push
- PR to the default branch, title the issue title; body:
  - what changed, ≤5 lines
  - `Closes #<N>`
  - each example from the issue's Behaviour list (E IDs) with the test that covers it
  - how it was verified; choices made, if any
- In T3: link the PR to this thread
- Done: the PR is open and linked

## 4. After the PR

Later turns in this thread, once the PR is open.

- Follow the Review section of the repo's AGENTS.md. Without one, leave findings and failing checks to the repo's review bots until the user asks
- Enable auto-merge only when the user asks
- A change the user asks for → commit and push it at once, so the bot never reviews a stale design
- A request outside the issue → file it as a new issue and link it; never a commit on this branch

## Report

One report with `$digest` covering both passes: delivered behavior, choices made, anything unverified, and the PR link when shipped. It ends there: no questions, proposals or next steps, unless blocked.
