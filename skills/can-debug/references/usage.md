# CAN Debug Usage

Use when validating CAN or CAN-FD communication.

Combines best with:

- `serial-monitor` to correlate firmware state with bus traffic.
- `workflow` for HIL bus validation.
- `peripheral-driver` when CAN peripheral setup or ISR behavior is suspect.
- `memory-analysis` if bus failures follow memory pressure or crashes.

Emits the bus validation contract from `shared/contracts.md`.
