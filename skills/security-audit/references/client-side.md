# Client-side and browser code

## Control checks

- Use context-appropriate rendering and encoding for untrusted content, including rich text and URLs. Trace DOM writes and object merges through any sanitizers and schema checks.
- Bind cross-origin messages to the expected sender and receiver. Check origin, source, message shape, and the authorization of any resulting operation.
- Keep cached responses and browser storage scoped to the correct account or tenant. Check service worker scope, cache replacement, and cleanup on logout or account switch.
- Enforce frame, navigation, and opener policy at the relevant context. Check sensitive UI actions for server-side authorization and responses for unnecessary cross-site visibility.

## Source evidence

Read rendering helpers, message listeners, service worker registrations, storage keys, routing, and header definitions. Check which headers come from the app and which depend on an edge or hosting configuration.
