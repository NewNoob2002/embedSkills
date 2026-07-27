# Embedded Skill Contracts

Use versioned, machine-readable evidence between skills and CI stages. Do not claim a field was verified when it was inferred. Paths are relative to the evidence bundle unless explicitly absolute.

## State-Change Preflight Contract

Create this record before flashing, resetting, halting/running a target, toggling DTR/RTS, writing a bus, changing instrument output, or writing target storage.

```yaml
safety_preflight:
  schema_version: 1
  timestamp_utc: "<RFC-3339 timestamp>"
  operation: "<flash|reset|debug-halt|bus-write|instrument-output|storage-write>"
  authorization: "<user request or approved test-plan reference>"
  target:
    board: "<board-or-target>"
    hardware_revision: "<revision-if-known>"
    probe_or_adapter_serial: "<serial-if-applicable>"
    transport: "<swd|jtag|uart|can|modbus|visa|storage|network>"
  artifact_or_stimulus: "<path-or-description>"
  limits: "<explicit electrical, address, payload, or storage bounds>"
  recovery_plan: "<rollback, reset, or safe-state plan>"
  approved: true
```

## Build Output Contract

```yaml
build_output:
  schema_version: 1
  created_at_utc: "<RFC-3339 timestamp>"
  project: "<name>"
  target: "<board-or-target>"
  mcu: "<mcu-if-applicable>"
  soc: "<soc-if-applicable>"
  operating_system: "<bare-metal|rtos|linux|other>"
  configuration: "<debug|release|custom>"
  source_revision: "<git-sha-or-equivalent>"
  toolchain: {id: "<compiler-id>", version: "<compiler-version>", target: "<target-triple>"}
  artifacts: {elf: "<path-if-produced>", hex: "<path-if-produced>", bin: "<path-if-produced>", map: "<path-if-produced>", metadata: "<path>", size_report: "<path-if-produced>", kernel: "<path-if-applicable>", dtbs: ["<path-if-applicable>"], rootfs: "<path-if-applicable>", image_manifest: "<path-if-applicable>"}
  checksums: {"<artifact-path>": "<sha256>"}
```

## Deployment Contract

```yaml
deployment_result:
  schema_version: 1
  created_at_utc: "<RFC-3339 timestamp>"
  safety_preflight: "<path>"
  target: {board: "<board>", hardware_revision: "<revision-if-known>", probe_serial: "<serial-if-known>"}
  tool: {id: "<openocd|jlink|idf|fastboot|dfu|ota|package-manager|vendor>", version: "<version>"}
  artifact: "<path>"
  artifact_sha256: "<sha256>"
  destination: "<flash-address|partition|slot|filesystem-path>"
  verified: true
  reset_after_deploy: true
  previous_state: "<version-or-slot-if-applicable>"
  final_state: "<version-or-slot>"
  rollback: {required: false, exercised: false, result: "<not-applicable|passed|failed>"}
  log: "<path>"
```

For multi-image deployments, emit one result per artifact/destination pair or an `artifacts` list with the same required fields. Never omit a raw binary or disk-image destination.

## Debug Session Contract

```yaml
debug_session:
  schema_version: 1
  created_at_utc: "<RFC-3339 timestamp>"
  safety_preflight: "<path-if-target-state-was-changed>"
  target: "<board-or-host>"
  server: "<openocd|jlink-gdb-server|gdbserver|core-dump|kernel-crash|vendor>"
  client: "<gdb-or-debug-client>"
  source_revision: "<git-sha-or-equivalent>"
  symbols: "<exact-elf-axf-vmlinux-or-debug-files>"
  build_ids: ["<deployed-build-id>"]
  sysroot: "<path-if-applicable>"
  diagnosis: "<confirmed diagnosis or bounded hypothesis>"
  transcript: "<path>"
  registers: "<path-if-captured>"
  backtrace: "<path-if-captured>"
  memory_dumps: ["<redacted-path-if-captured>"]
```

## Runtime Monitor Contract

```yaml
runtime_monitor:
  schema_version: 1
  created_at_utc: "<RFC-3339 timestamp>"
  safety_preflight: "<path-if-reset-or-line-control-was-used>"
  transport: "<uart|rtt|swo|itm|journal|syslog|custom>"
  settings: {port: "<port-if-any>", baud: "<baud-if-applicable>", channel: "<channel-if-applicable>"}
  capture: "<raw-log-path>"
  normalized_events: "<jsonl-path-if-produced>"
  required_events: ["<event-name>"]
  dropped_or_invalid_bytes: 0
  redaction: "<none|rules-or-path>"
  passed: true
```

## Bus and Instrument Validation Contract

Use one `interface` value and only its matching settings block. Store active frames, writes, or SCPI commands in `stimulus`; omit it for passive capture.

```yaml
bus_validation:
  schema_version: 1
  created_at_utc: "<RFC-3339 timestamp>"
  safety_preflight: "<path-if-active-stimulus>"
  interface: "<can|can-fd|modbus-rtu|modbus-tcp|visa-scpi|custom>"
  adapter_or_resource: "<adapter-channel-or-VISA-resource>"
  settings:
    can: {nominal_bitrate: "<bit/s>", data_bitrate: "<bit/s-if-can-fd>", listen_only: true}
    modbus_rtu: {port: "<port>", baud: "<baud>", parity: "<parity>", stop_bits: "<count>"}
    modbus_tcp: {host: "<host>", port: 502, unit_id: "<unit-id>"}
    visa_scpi: {backend: "<backend>", timeout_ms: "<timeout>", safe_limits: "<limits>"}
  requirements: ["<requirement-id>"]
  stimulus: "<path-or-redacted-record-if-active>"
  measurements_or_responses: "<path>"
  raw_capture: "<path>"
  report: "<path>"
  cleanup: {required: false, completed: true, final_state: "<safe-state>"}
  passed: true
```

## Release Evidence Contract

```yaml
release_evidence:
  schema_version: 1
  version: "<version>"
  source_revision: "<git-sha-or-equivalent>"
  safety_preflights: ["<path>"]
  build_outputs: ["<path>"]
  deployments: ["<path>"]
  debug_sessions: ["<path>"]
  runtime_monitors: ["<path>"]
  bus_validations: ["<path>"]
  tests: ["<path>"]
  reviews: ["<path>"]
```

## Code Review Contract

```yaml
review_result:
  schema_version: 1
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
  schema_version: 1
  source_revision: "<git-sha-or-equivalent>"
  artifact_checksums: {"<artifact-path>": "<sha256>"}
  safety_preflight: "<path-if-hardware-stimulus>"
  level: "<host-unit|target-unit|integration|hil>"
  target: "<host-or-board>"
  command: "<exact-command>"
  timing: {started_at_utc: "<RFC-3339>", duration_ms: 0, timeout_ms: 0}
  attempts: 1
  passed: true
  counts: {total: 0, passed: 0, failed: 0, skipped: 0}
  classified_failures: ["<failure-taxonomy-id>"]
  log: "<path>"
  coverage: "<path-if-available>"
  requirements: ["<requirement-id>"]
```
