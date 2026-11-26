# Validation and reporting

## Verify candidates

Give a fresh read-only reviewer each candidate and its source references. Ask
them to trace the source independently, look for an enforced control that
resolves the issue, and check the stated consequence. The audit coordinator
owns the reports. When a fresh reviewer is unavailable, make a separate
verification pass and mark any remaining candidate `needs_validation` with the
missing independent check.

- `confirmed` means independent review established the source path, control
  failure, and consequence. Assign `critical`, `high`, `medium`, or `low` based
  on evidenced prerequisites and impact. Recommend a fix at the failed control.
- `needs_validation` means a source-grounded claim depends on a missing fact or
  review. Specify what evidence would settle it. Leave severity unset.
- `rejected` means the source disproves the claim. Record the counterevidence.

## Write and check the records

Use repository-relative `path:line` locations in `source_refs`. Use a list for
`units`, `source_refs`, and `coverage_ids`. Keep each other field a nonempty
string except `source_ref`, which can be `null` without a repository revision.

| File | Contents |
| --- | --- |
| `coverage-ledger.json` | Object with `target`, `source_ref`, `scope`, `profile`, and `units`. Describe the worktree state in `source_ref` when available. Each unit has `id`, `entry_point`, `boundary`, `control`, `source_refs`, `status`, and `notes`. The final statuses are `reviewed`, `blocked`, `deferred`, and `out_of_scope`. A reviewed unit cites the evidence in `source_refs` and describes the check in `notes`. Otherwise `notes` gives the reason. |
| `findings.json` | List of deduplicated findings. Each has `id`, `coverage_ids`, `status`, `source_refs`, `claim`, and `verification`. A `confirmed` finding also has `severity` and `fix`. A `needs_validation` finding has `missing_evidence`. |
| `REPORT.md` | Scope, profile, revision, boundaries reviewed, coverage gaps, confirmed findings in severity order, and open validation questions. Give source links and fixes for confirmed findings. Explain the consequence and its prerequisites without reproduction steps. |

From the skill directory, run the bundled validator against the report
directory. It reads only the two JSON files and requires Python 3.

```sh
python3 scripts/validate_report.py /path/to/report-directory
```

Correct validation errors, then reconcile the Markdown report with the records.
For inline reports or when Python is unavailable, check the same field, status,
and ID rules manually. Mark blocked or deferred work as gaps. If there are no
confirmed findings, summarize what was reviewed and what remains open.
