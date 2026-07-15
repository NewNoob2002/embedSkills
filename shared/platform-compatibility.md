# Platform Compatibility

Use this matrix to choose the right skill and tool path.

| Platform | Build | Flash | Debug | Monitor | Notes |
| --- | --- | --- | --- | --- | --- |
| Generic Cortex-M CMake | build-cmake | flash-openocd or flash-jlink | debug-gdb-openocd or debug-jlink | serial-monitor | Prefer existing project configs. |
| STM32 HAL | build-cmake | flash-openocd or flash-jlink | debug-gdb-openocd or debug-jlink | serial-monitor | Validate CubeMX user code blocks and linker script memory. |
| ESP-IDF | build-idf | flash-idf | debug-gdb-openocd or vendor tools | serial-monitor | Preserve sdkconfig and partition table. |
| Embedded Linux (Yocto/Buildroot) | embedded-linux-development | deploy-embedded-linux | debug-embedded-linux | serial-monitor or system logs | Preserve image manifest, DTB, modules, rootfs, and update rollback path. |
| J-Link RTT-first projects | build-cmake | flash-jlink | debug-jlink | serial-monitor | RTT logs may be runtime evidence. |
| RTOS projects | build-cmake or build-idf | target-specific | target-specific | serial-monitor | Add rtos-debug for scheduler issues. |
| Bus-heavy products | project-specific | project-specific | project-specific | serial-monitor | Add can-debug, modbus-debug, or visa-debug. |
| C/C++ review or tests | code-review-c-cpp | target-specific | target-specific | test-embedded-firmware | Combine semantic review, analyzers, host tests, and hardware evidence. |

## Probe Selection

- ST-Link: common for STM32, works with OpenOCD and vendor tools.
- CMSIS-DAP: portable OpenOCD/pyOCD path for many Cortex-M targets.
- J-Link: strong GDB Server and RTT support.
- ESP serial bootloader: standard ESP-IDF flashing path.

## Artifact Expectations

- Cortex-M debug builds should retain ELF/AXF symbols.
- Release builds should store checksums and map files.
- IDF builds should preserve app, bootloader, partition table, ELF, map, and flash args.
- Embedded Linux builds should preserve toolchain/sysroot identity, kernel, DTBs, modules, bootloader artifacts, rootfs/image manifest, licenses/SBOM when available, and checksums.
