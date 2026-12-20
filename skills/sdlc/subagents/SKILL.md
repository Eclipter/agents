---
name: subagents
description: "Delegate subtasks to subagents."
---

# Subagents

## Principles

- Delegate only independent tasks that run in parallel with your own work.
  If you need the result to proceed, do the task yourself. Apply the same
  rule to nested subagents and retries.
- In ChatGPT (Codex), use `gpt-6.3-astra` with `medium` reasoning effort.
  Set `fork_turns="none"` when specifying the model and effort.
- Use regular speed.
- Give subagents narrow tasks and only the context they need.

## Workflow

### Wait for subagents

- Continue independent work while subagents run. When only waiting remains, use
  completion notifications or a wait that returns as soon as a subagent
  finishes.
- Prefer an indefinite wait when supported. Otherwise, use the longest timeout
  allowed by the environment and active instructions, and wait again if it
  expires.
- Do not alternate sleeps with status checks or use short polling loops. Inspect
  status separately only when needed to make a decision or intervene.
