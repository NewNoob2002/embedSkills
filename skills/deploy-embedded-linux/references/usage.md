# Embedded Linux Deployment Routing

Choose the least destructive supported path:

1. Application/service update through the product package or update mechanism.
2. Signed A/B or OTA bundle with health check and rollback.
3. Recovery, fastboot, DFU, U-Boot, or vendor programmer for named partitions.
4. Raw removable-media imaging only when the exact device, layout, and recovery path are proven.

Before state changes, read `shared/safety.md` and preserve stable board identity, artifact checksum, destination, previous slot/version, and unique-data boundaries. After deployment, verify content and boot health; a successful write command alone is not deployment success.
