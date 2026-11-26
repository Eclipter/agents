# Resource exhaustion and availability

## Control checks

- Bound expensive work before allocation or dispatch. Check limits for parsing, decompression, pagination, and repeated downstream calls.
- Bound the lifetime and total count of queued work, open connections, cached entries, and temporary files. Error, cancellation, and timeout paths release resources.
- Apply aggregate and per-principal limits where work is admitted. Check concurrency budgets, queue isolation, and scheduling across shared workers and dependencies.
- Bound retries and propagate deadlines. Review fallback and recovery paths for equivalent limits, backpressure, and safe recovery from partial work.

## Source evidence

Read admission controls, limit defaults, queues, cancellation handlers, and topology configuration. Record unknown runtime overrides, worker counts, dependency capacity, and infrastructure rate limits.
