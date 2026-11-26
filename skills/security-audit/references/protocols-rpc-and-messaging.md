# Protocols, RPC, and messaging

## Control checks

- Agree on frame boundaries and message semantics across readers and writers. Check size limits, schema versions, and policies for missing, duplicate, or unknown fields before dispatch.
- Bind the authenticated caller or delegated identity to the RPC method and resource. Read interceptors, generated bindings, and handlers together.
- Scope broker publishers and consumers to the expected topic, queue, and tenant. Recheck ownership when work moves through retries, dead-letter queues, or operator requeues.
- Bind replay protection and idempotency to the principal and operation. Check how state changes, side effects, and acknowledgments stay consistent after errors or out-of-order deliveries.

## Source evidence

Read protocol definitions, dispatch tables, authentication middleware, broker policies, and existing assertions about delivery and ordering. Record effective broker grants, transport identities, or generated code that the repository does not establish.
