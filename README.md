**English** | [简体中文](README.zh-CN.md)

# PaeoniaOS/devices

[![CI](https://github.com/PaeoniaOS/devices/actions/workflows/ci.yml/badge.svg)](https://github.com/PaeoniaOS/devices/actions/workflows/ci.yml) [![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-23644C)](LICENSE) [![Docs](https://img.shields.io/badge/Docs-paeoniaos.com-D62846)](https://paeoniaos.com/devices/)

Declarative device manifests (`devices/<vendor>/<codename>/`) and the active porting matrix for HarmonyOS & OpenHarmony targets. PaeoniaOS is not a standalone OS distribution and hosts zero vendor firmware or commercial system images; see [`LEGAL.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.md).

## Registered Devices

| Device | Codename | Form | SoC | Status | Repos & Manifest |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Xiaomi 15S Pro | `dijun` | `phone` | `xiaomi-xring-o1` | Stage 3: hardware adaptation; Day-0 `SELinux Enforcing=1` (`neverallow == 0`) | [`xiaomi-xring-o1-bsp`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp) / [`xiaomi-xring-o1-kernel`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-kernel) / [`devices/xiaomi/dijun/`](devices/xiaomi/dijun/) |

Full active roster (9 SoCs, 13 confirmed devices, and shared reuse pools): [`PORTING-MATRIX.md`](PORTING-MATRIX.md) ([简体中文](PORTING-MATRIX.zh-CN.md)). `Huawei Qingyun L420x` (`hisilicon-charlotte`, Stage 1 minimal boot with CPU/DRM frames; native OHOS desktop blocked at `SA10`, GPU/HVGR not started) has public sources in [`hisilicon-charlotte-bsp`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-bsp) and [`hisilicon-charlotte-kernel`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-kernel); manifest registration is pending.

## Directory Layout

Each registered device owns `devices/<vendor>/<codename>/` with:
- `device.yaml`: manifest validated against [`PaeoniaOS/builder/schemas/device.schema.json`](https://github.com/PaeoniaOS/builder/blob/main/schemas/device.schema.json) (`soc.bsp_repo`, `soc.kernel_repo`, `soc.bsp_profile`, optional `soc.device_overlay_repo`, `kernel.dtbo_target`, `compatibility`).
- `capabilities.json`: hardware capability switches read by `PaeoniaOS/core/device-parts/control-center`.
- `tier0-preload.txt`: hot shared libraries (`>= 64 KiB`) kept uncompressed in the 16-worker EROFS profile.
- `README.md` & `README.zh-CN.md`: board summary, hardware matrix link, and local checks.

Sibling devices on the same SoC each get their own `devices/<vendor>/<codename>/` directory while sharing `PaeoniaOS-Devices/<vendor>-<soc>-{bsp,kernel}` via distinct `bsp_profile` / `device_overlay_repo` and `dtbo_target` entries.

## Validation

```bash
python3 scripts/validate_registry.py
python3 scripts/check_hygiene.py
```

## Links & License

- Entry hub & docs: [`PaeoniaOS/PaeoniaOS`](https://github.com/PaeoniaOS/PaeoniaOS) | [`paeoniaos.com/devices/`](https://paeoniaos.com/devices/) | [`PaeoniaOS/builder`](https://github.com/PaeoniaOS/builder) | [`DEVICE-GUIDELINES.md`](https://github.com/PaeoniaOS/.github/blob/main/DEVICE-GUIDELINES.md)
- License & contributing: [Apache-2.0](LICENSE). Commits require DCO 1.1 sign-off (`git commit -s`); see [`CONTRIBUTING.md`](https://github.com/PaeoniaOS/.github/blob/main/CONTRIBUTING.md). Independent open-source project; not affiliated with any hardware vendor.
