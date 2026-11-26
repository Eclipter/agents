# Supply chain and release

## Control checks

- Build from dependency versions and artifacts whose identity the build verifies. Check lockfiles, registry routing, integrity checks, and inputs to dependency and build scripts.
- Scope CI credentials and permissions to each job and its trigger. Review which checkout, workflow, artifacts, and cache entries a privileged job trusts.
- Authorize publishing for the intended source revision and package namespace. Check how signing and provenance bind artifacts to the build and how consumers verify that binding.
- Verify updater metadata and artifacts before installation. Check key rotation, channel separation, and policy for installing older versions.

## Source evidence

Read manifests, lockfiles, CI workflows, publishing and signing configuration, and updater code. Record repository protection, runner permissions, registry rules, or key custody policies that live outside the codebase.
