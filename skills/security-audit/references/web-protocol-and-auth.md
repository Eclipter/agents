# Web protocol and authentication

## Control checks

- Align request parsing and canonicalization across gateway, router, and app. Scope cached responses by the request attributes and principal that determine their contents.
- Apply session cookie and request-origin controls to the routes that need them. Rotate credentials on privilege changes and invalidate the intended sessions on logout or revocation.
- In federated authentication, bind the returned identity to the expected issuer, audience, redirect destination, and initiating session. Verify token claims and request-binding state at the point of use.
- Keep MFA, passkey enrollment, account linking, and recovery within the intended account and assurance requirements. Review how a successful transition changes existing credentials and sessions.
- Scope API keys and client certificates to the intended principal, operation, and lifetime. Trace certificate verification and identity forwarding across TLS termination.

## Source evidence

Read gateway and cache rules, route middleware, cookie settings, token verification, account transitions, and credential stores. Record unknown edge behavior, identity-provider settings, or deployed TLS policy.
