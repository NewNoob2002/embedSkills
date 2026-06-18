# Serial Monitor Usage

Use after flashing, during HIL, or when runtime observability is needed without an interactive debugger.

Combines best with:

- `flash-openocd`, `flash-jlink`, or `flash-idf` for reset-to-log capture.
- `debug-jlink` for RTT-backed workflows.
- `workflow` for required event gating.
- `modbus-debug`, `can-debug`, or `visa-debug` to correlate protocol actions with logs.

Emits the runtime monitor contract from `shared/contracts.md`.
