---
name: subagents
description: Which model to give a subagent. Use before delegating work.
---

# Subagents

Hand off a task when it would flood your context (many files, long output) or splits into independent pieces; do small tasks yourself. The prompt is all the subagent sees: give it the paths, decisions and the answer shape you want, and ask for a short return. Relay its result to the user as what needs them first, then status in one line.

| Model | Use for |
|---|---|
| Claude Haiku 5.5 (`haiku`) | simple lookups: files, callers, usages, config |
| Claude Opus 5.5 (`opus`) | everything else; the default |
| Claude Fable 5.2 (`fable`) | when you need the strongest model, at 2× Opus price |
