# Build CMake Usage

Use after `workflow` selects a CMake-based project and before any flash or debug skill.

Combines best with:

- `flash-openocd` or `flash-jlink` for deployment.
- `debug-gdb-openocd` or `debug-jlink` for symbol-aware debugging.
- `memory-analysis` for map and size review.
- `static-analysis` when `compile_commands.json` is available.

Consumes project source and emits the build output contract from `shared/contracts.md`.
