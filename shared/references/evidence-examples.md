# Evidence Examples

## Flash Evidence

```json
{
  "tool": "openocd",
  "probe": "stlink",
  "probe_serial": "066EFF555051897267233634",
  "artifact": "build/stm32f407/debug/firmware.elf",
  "artifact_sha256": "example",
  "verified": true,
  "reset_after_flash": true,
  "log": "artifacts/flash/openocd-flash.log"
}
```

## Runtime Event

```json
{"ts_ms": 154, "level": "info", "module": "boot", "event": "boot.complete"}
```

## CAN Evidence

```json
{
  "interface": "can",
  "adapter": "can0",
  "bitrate": 500000,
  "frames": [
    {"ts": 0.102, "id": "0x180", "dlc": 8, "data": "0102030405060708"}
  ],
  "passed": true
}
```
