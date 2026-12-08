---
name: refactor
description: Refactor existing code to simplify its design while preserving observable behavior.
---

# Refactor

Infer the target from the request and conversation. Ask only if it remains unclear.

Aim for code that is easier to understand and change. Prefer removing unnecessary machinery and clarifying responsibilities; introduce abstractions only when they simplify a present problem.

Preserve observable behavior through small, coherent transformations. Use relevant checks before and after changes, adding regression tests where needed to protect affected behavior.

Stop when the intended simplification is achieved. Report what needs the user first (decisions, remaining uncertainty), else "Nothing needs you."; then one line on what became simpler and whether it is verified. Checks and details only when the user asks.
