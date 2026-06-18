# Modbus Debug Usage

Use when firmware exposes or consumes Modbus RTU/TCP.

Combines best with:

- `serial-monitor` to correlate register access with firmware logs.
- `visa-debug` when instruments provide stimulus or measurement.
- `workflow` for HIL protocol gates.
- `peripheral-driver` when UART/RS-485 driver behavior is suspect.

Emits the bus validation contract from `shared/contracts.md`.
