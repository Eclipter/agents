# Control checks

Match each coverage unit to the control that protects the resource. Follow the value or principal through normalization, authorization, and the protected operation. Check alternate entry points, shared helpers, and error paths for the same invariant.

| Control | Check in source |
| --- | --- |
| Authorization | Each read, write, or administrative action binds the authenticated principal to the specific resource and operation. Include list, bulk, and background paths. |
| Interpreter boundaries | Database parameters stay separate from query text. Process arguments, templates, and deserialized values stay within the types and operations the caller permits. |
| File and archive access | The resolved file remains inside the intended root through the actual open or write. Check link policy, file ownership, and archive destination checks. |
| Outbound requests | The destination policy applies to the address actually used, including redirect handling. Review URL parsing, resolution, allowed schemes, and egress configuration together. |
| Input and output | Validation and interpretation agree on the accepted representation. Output encoding fits the receiving context. Responses and error paths disclose only fields the principal may see. |
| Secrets and cryptography | Randomness, key selection, verification, and storage use vetted primitives with the required scope and lifecycle. Check whether keys or tokens reach logs, caches, or artifacts. |
| State changes | Transaction boundaries keep authorization, updates, and side effects consistent under retries and concurrent requests. |

Use the domain guides for control-specific evidence. State what depends on an effective runtime policy, inherited configuration, or unavailable source before drawing a conclusion.
