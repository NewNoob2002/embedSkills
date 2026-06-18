# STM32 HAL Development Usage

Use for STM32 HAL, LL, CubeMX, clock tree, pinmux, DMA, interrupt, and board support work.

Combines best with:

- `peripheral-driver` for focused driver implementation.
- `build-cmake` for generated and hand-written source integration.
- `flash-openocd` or `flash-jlink` for board validation.
- `debug-gdb-openocd` or `debug-jlink` for target faults.
- `memory-analysis` for linker script and section issues.

Prefer existing project conventions and preserve CubeMX user-code regions.
