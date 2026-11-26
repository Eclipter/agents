# Cloud and deployment

## Control checks

- Bind cloud permissions to the workload identity, expected audience, and resources the workload needs. Review role trust, delegation, and identity federation alongside resource policies.
- Trace ingress and egress across gateways, private networks, and control-plane interfaces. Check that trusted identity headers originate at the configured boundary and that protected services require the intended authentication.
- Give containers and workloads the minimum privileges, mounts, and service account access they require. Read the final manifest with its overlays, base image, and admission policy.
- Keep secrets in controlled stores. Check injection, logging, rotation, and revocation across deploys and rollbacks.
- Scope managed storage and event producers or consumers to their intended accounts and resources. Review policy for object ownership, encryption, and event origin.

## Source evidence

Read infrastructure definitions, policy documents, manifests, deployment workflows, and checked-in environment overlays. Record missing account-level policies, admission controls, or environment overrides as unknowns.
