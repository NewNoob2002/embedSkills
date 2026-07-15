# Embedded Skill Contracts

Use these contracts to pass evidence between skills and CI stages.

## Build Output Contract

```yaml
build_output:
  project: "<name>"
  target: "<board-or-target>"
  mcu: "<mcu-if-applicable>"
  soc: "<soc-if-applicable>"
  operating_system: "<bare-metal|rtos|linux|other>"
  configuration: "<debug|release|custom>"
  source_revision: "<git-sha-or-equivalent>"
  toolchain:
    id: "<compiler-id>"
    version: "<compiler-version>"
  artifacts:
    elf: "<path>"
    hex: "<path>"
    bin: "<path>"
    map: "<path>"
    metadata: "<path>"
    size_report: "<path>"
    kernel: "<path-if-applicable>"
    dtbs:
      - "<path-if-applicable>"
    rootfs: "<path-if-applicable>"
    image_manifest: "<path-if-applicable>"
  checksums:
    "<artifact-path>": "<sha256>"
```

## Deployment Contract

```yaml
deployment_result:
  tool: "<openocd|jlink|idf|probe-rs|pyocd|fastboot|dfu|ota|package-manager|vendor>"
  probe: "<probe-type>"
  probe_serial: "<serial-if-known>"
  target_voltage: "<volts-if-known>"
  artifact: "<path>"
  destination: "<flash-address-or-partition>"
  artifact_sha256: "<sha256>"
  verified: true
  reset_after_flash: true
  log: "<path>"
```

For multi-image deployments, emit one `deployment_result` per artifact/destination pair or add an `artifacts` list with a checksum and destination for every entry. Never omit the destination for a raw binary or disk image.

## Debug Session Contract

```yaml
debug_session:
  server: "<openocd|jlink-gdb-server|gdbserver|core-dump|kernel-crash|vendor>"
  client: "<gdb-or-debug-client>"
  symbols: "<exact-elf-axf-vmlinux-or-debug-files>"
  build_ids: ["<deployed-build-id>"]
  sysroot: "<path-if-applicable>"
  transcript: "<path>"
  registers: "<path>"
  backtrace: "<path>"
  memory_dumps:
    - "<path>"
```

## Runtime Monitor Contract

```yaml
runtime_monitor:
  transport: "<uart|rtt|swo|itm|journal|syslog|custom>"
  settings:
    port: "<port-if-any>"
    baud: 115200
  capture: "<raw-log-path>"
  normalized_events: "<jsonl-path>"
  required_events:
    - "<event-name>"
  passed: true
```

## Bus Validation Contract

```yaml
bus_validation:
  interface: "<can|modbus|visa|scpi|custom>"
  adapter: "<adapter-or-resource>"
  settings:
    bitrate: 500000
    port: "<port-if-any>"
  requirements:
    - "<requirement-id>"
  raw_capture: "<path>"
  report: "<path>"
  passed: true
```

## Release Evidence Contract

```yaml
release_evidence:
  version: "<version>"
  source_revision: "<git-sha-or-equivalent>"
  build_output: "<path>"
  deployment_result: "<path>"
  debug_session: "<path-if-used>"
  runtime_monitor: "<path>"
  bus_validation:
    - "<path>"
  tests:
    - "<path>"
  reviews:
    - "<path>"
```

## Code Review Contract

```yaml
review_result:
  source_revision: "<git-sha-or-equivalent>"
  scope: ["<path-or-change>"]
  toolchain_context: "<compiler-target-and-language-standard>"
  findings:
    - severity: "<critical|high|medium|low>"
      location: "<file:line>"
      category: "<correctness|safety|concurrency|portability|security|maintainability>"
      evidence: "<why-this-is-a-real-defect>"
      recommendation: "<smallest-safe-fix>"
  verification: ["<command-or-evidence>"]
```

## Test Result Contract

```yaml
test_result:
  level: "<host-unit|target-unit|integration|hil>"
  source_revision: "<git-sha-or-equivalent>"
  target: "<host-or-board>"
  command: "<exact-command>"
  passed: true
  counts: {total: 0, passed: 0, failed: 0, skipped: 0}
  log: "<path>"
  coverage: "<path-if-available>"
  requirements: ["<requirement-id>"]
```
