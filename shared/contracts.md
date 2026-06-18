# Embedded Skill Contracts

Use these contracts to pass evidence between skills and CI stages.

## Build Output Contract

```yaml
build_output:
  project: "<name>"
  target: "<board-or-target>"
  mcu: "<mcu>"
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
  checksums:
    elf_sha256: "<sha256>"
```

## Deployment Contract

```yaml
deployment_result:
  tool: "<openocd|jlink|idf|probe-rs|pyocd|vendor>"
  probe: "<probe-type>"
  probe_serial: "<serial-if-known>"
  target_voltage: "<volts-if-known>"
  artifact: "<path>"
  artifact_sha256: "<sha256>"
  verified: true
  reset_after_flash: true
  log: "<path>"
```

## Debug Session Contract

```yaml
debug_session:
  server: "<openocd|jlink-gdb-server|pyocd|probe-rs|vendor>"
  client: "<gdb-or-debug-client>"
  symbols: "<exact-elf-or-axf>"
  transcript: "<path>"
  registers: "<path>"
  backtrace: "<path>"
  memory_dumps:
    - "<path>"
```

## Runtime Monitor Contract

```yaml
runtime_monitor:
  transport: "<uart|rtt|swo|itm|custom>"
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
```
