# Desktop, mobile, and local IPC

## Control checks

- Validate deep links, intents, and callbacks before changing account or application state. Bind authentication callbacks to the request and session that initiated them.
- Restrict webview navigation and native bridge calls to the intended origin and operation. Check whether permissions persist after navigation or a frame change.
- Authorize IPC and exported components against the caller identity and requested action. Read both the registration and the handling code for the release build.
- Give privileged helpers narrow operations and validate local file ownership and permissions at use. Review file creation, update, and removal for consistent directory and link handling.
- Keep tokens and sensitive data in the platform's protected storage. Check cleanup and access across logout, account switch, backup, restore, and device lock.

## Source evidence

Read manifests, entitlements, link registrations, IPC method tables, webview settings, and storage wrappers. Capture platform version, signing policy, and build-variant assumptions when they affect the effective control.
