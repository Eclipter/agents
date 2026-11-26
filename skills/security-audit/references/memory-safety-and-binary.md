# Memory safety and binary interfaces

## Control checks

- Check that lengths, offsets, and allocation sizes are representable before arithmetic or conversion. The actual read, write, or copy stays within the checked bounds.
- Keep memory valid for every use. Review ownership transfers, initialization, aliasing, cleanup, and synchronization across error paths and callbacks.
- Verify that foreign function interfaces agree on types, layout, alignment, calling conventions, and allocator ownership. Keep caller-provided lengths and the associated buffers consistent.
- Restrict binary and plugin loading to trusted locations or verified artifacts. Check load order and permissions on dependencies.
- Check credentials and access controls at privileged interfaces before operations on memory or device state. Review user-to-kernel copies and resource cleanup against the same lifetime and bounds rules.

## Source evidence

Read unsafe blocks, parser and allocation helpers, foreign declarations, loader rules, and build settings. Record unknown ABI, architecture, feature flags, or platform protections.
