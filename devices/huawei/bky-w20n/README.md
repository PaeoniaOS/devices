**English** | [简体中文](README.zh-CN.md)

# Huawei MatePad Air 2024 (Soft Light Edition) (`bky-w20n`) - Stage 3 (Hardware Adaptation)

Device manifest and capability index for **Huawei MatePad Air 2024 (Soft Light Edition) (`bky-w20n`, HiSilicon `Kirin T90` / `hisilicon-charlotte`)**.

> **Bringing HarmonyOS to more devices.** PaeoniaOS is an open-source porting community, not a standalone operating system.

## Related Repositories (`PaeoniaOS-Devices`)

- **Hardware Adaptation**: [`PaeoniaOS-Devices/hisilicon-charlotte-bsp`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-bsp) (`profiles/huawei/bky-w20n/`)
- **Hardware & Driver Matrix**: [Huawei MatePad Air 2024 (Soft Light Edition) Hardware Status](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-bsp/blob/main/profiles/huawei/bky-w20n/HARDWARE.md)
- **Kernel & DeviceTree**: [`PaeoniaOS-Devices/hisilicon-charlotte-kernel`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-kernel) (`main`)
- **Board Overlay (Private Incubation)**: [`PaeoniaOS-Devices/huawei-bky-w20n-overlay`](https://github.com/PaeoniaOS-Devices/huawei-bky-w20n-overlay)
- **Firmware Quarantine (Permanent Private)**: [`PaeoniaOS-Devices/huawei-bky-w20n-firmware`](https://github.com/PaeoniaOS-Devices/huawei-bky-w20n-firmware)

## Files in This Directory

- [`device.yaml`](device.yaml): Declarative device manifest validated by `scripts/validate_registry.py`.
- [`capabilities.json`](capabilities.json): Hardware feature flags consumed by the system control center.
- [`tier0-preload.txt`](tier0-preload.txt): Hot shared libraries kept uncompressed under the EROFS profile.

## Safety Red Lines

- Writable flash whitelist: `boot`, `ramdisk`, `super` only; seller 9 locked partitions (`sdd3..sdd11`: `modem_secure`, `nvme`, `conn_calidata`, `certification`, `oeminfo`, `secure_storage`, `modemnvm_factory`, `modemnvm_backup`, `modemnvm_img`) are strictly untouched.
- Zero remote proprietary blobs (`byof_inputs.zero_remote_blobs: true`).

## Local Validation

```bash
python3 scripts/validate_registry.py
python3 scripts/check_hygiene.py
```
