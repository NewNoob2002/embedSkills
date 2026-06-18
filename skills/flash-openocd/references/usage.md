# Flash OpenOCD Usage

Use after a build skill has produced an ELF, HEX, or BIN artifact.

Combines best with:

- `build-cmake` for artifact production.
- `debug-gdb-openocd` for immediate post-flash debug.
- `serial-monitor` for boot evidence.
- `workflow` for CI/HIL orchestration.

Consumes the build output contract and emits the deployment contract from `shared/contracts.md`.
