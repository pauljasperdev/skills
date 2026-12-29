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

Overrides every ask, propose and open question in `implement` and `improve`.

- Decide open choices yourself; stated outcomes are fixed, mechanisms aren't
- A stated interface is fixed while another open issue uses it (the issue's `Shared:` line, else search the open issues for its name); any other is a mechanism: shrink or drop it when the goal works without it
- An issue's file list is a hint; change the files the goal needs
- Apply every valid finding and cut in this run; reject the rest with a reason
- Blocked = missing access, an unauthorized destructive step, a contradictory request, or a decision the issue leaves to its owner

## 1. Implement

- Follow [implement](../implement/SKILL.md) in full, including its Review
- Blocked → on an issue, Ship's first bullet; give implement's Report and stop
- Done: implement's Report written

## 2. Improve

- Only now read [improve](../improve/SKILL.md); follow it in full over the implementation just built

## 3. Ship

Only on an issue: a number given (`/build 12`) or the branch `<prefix>/<N>-<slug>`. Without an issue, stop after Improve.

- Blocked → comment what is missing on the issue, end the run; no PR
- Ship only when both passes are done, checks pass and no valid finding is left unfixed
- Commit on the issue branch in the repo's commit style; push
- One small PR: one change, reviewed in one sitting. An issue that outgrows it → a [GitHub stack](https://docs.github.com/en/pull-requests/get-started/about-stacked-prs): each PR's base is the branch of the PR below, each merges with unfinished work hidden the way the repo says, the top one closes the issue
- Base: the default branch, or the branch the prompt says to stack on; the PR joins that PR's stack (T3's `pull_request_create` with `base` does it, else `gh stack link`)
- Title: the issue title; body:
  - what changed, ≤5 lines
  - `Closes #<N>`
  - each example from the issue's Behaviour list (E IDs) with the test that covers it
  - how it was verified; choices made, if any; each stated interface changed or dropped, with why
- In T3: link the PR to this thread
- Done: the PR is open and linked

## 4. After the PR

Later turns in this thread, once the PR is open.

- Follow the Review section of the repo's AGENTS.md. Without one, leave findings and failing checks to the repo's review bots until the user asks
- Enable auto-merge only when the user asks
- In a stack, GitHub retargets the PRs above a merged one; a change to a lower PR → rebase the ones above it and push
- What the user asks for goes into this PR: commit and push it at once, so the bot never reviews a stale design; a feature of its own → offer an issue

## Report

One report with `$digest` covering both passes, choices made, and the PR link when shipped. No questions or follow-ups unless blocked.
