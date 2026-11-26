# Source review

1. Start with boundaries that protect the most sensitive operations or data.
  Trace the calling principal through the entry point, enforced controls, and
  protected operation. Check shared middleware, defaults, alternate callers,
  and error paths. For tenant isolation, for example, follow the identity
  established by the request handler through the ownership check, query, and
  cache key.
2. Record the specific control checked, the relevant source references, and the
  result in the coverage ledger. If an effective setting or source dependency
  is missing, name it. For example, a gateway rule can affect whether an
  internal handler is reachable by a lower-trust identity.
3. In standard and deep audits, make a second pass over route registrations,
  background jobs, configuration defaults, and delivery manifests for omitted
  entry points and indirect paths. Add missing units and review them within
  scope. In all profiles, give unfinished units a reason before reporting
  coverage.
4. For each candidate, record the lower-trust principal, prerequisite, reachable
  source path, intended control, root cause, affected resource, and consequence.
  Merge candidates with the same root cause and link all applicable units.

Keep evidence to source references and a description of the control and its
effect. Distinguish checked code from unobserved deployment behavior.
