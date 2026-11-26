# Reconnaissance

1. Record the canonical target root, selected paths or diff, and the Git
  revision and worktree state when available. Trace shared controls outside
  scoped paths when they can change the behavior of code in scope.
2. Inspect entry point registrations, configuration, and source for principals,
  protected operations, and the controls between them. Use checked-in tests to
  identify intended behavior. Record deployment facts that source cannot settle.
3. Create a ledger entry for each materially distinct entry point, boundary,
  and control. Derive a stable ID from those values using repository-relative
  names. Keep line numbers and verdicts in the evidence fields. For scoped
  audits, record identified exclusions as `out_of_scope`.
4. Use prior audits of this repository to prioritize changed controls, blocked
  work, and unresolved findings. Check that the relevant source and conditions
  still apply before carrying any conclusion forward. Coverage counts only if
  the current run rechecks the evidence.

## Profiles

- `quick` makes one pass through the highest-priority controls and records the
  remaining work as `deferred`.
- `standard` reviews in-scope units and makes a second pass over entry point
  registrations and configuration to find missing units.
- `deep` also breaks out important lifecycle paths and, when available, asks
  a fresh read-only reviewer to check the coverage plan for omissions. Report
  any missing independent coverage pass as a limit of the run.

Record the profile and any bounds in the ledger. All profiles use the same
evidence and verification requirements for findings.
