**English** | [简体中文](README.zh-CN.md)

# PaeoniaOS/devices

[![CI](https://github.com/PaeoniaOS/devices/actions/workflows/ci.yml/badge.svg)](https://github.com/PaeoniaOS/devices/actions/workflows/ci.yml) [![Latest Release](https://img.shields.io/github/v/release/PaeoniaOS/devices?include_prereleases&label=Release)](https://github.com/PaeoniaOS/devices/releases) [![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-23644C)](LICENSE) [![Docs Portal](https://img.shields.io/badge/Docs-PaeoniaOS_Portal-D62846)](https://paeoniaos.com/devices/)

**Supported Device Registry & Declarative Manifest Index for HarmonyOS & OpenHarmony Porting (`devices/<vendor>/<codename>/`)**

> **Official Documentation**: [Supported Devices Matrix — PaeoniaOS Docs Portal](https://paeoniaos.com/devices/) | **[Active Porting Matrix (9 Chipsets / 12 Devices & Shared Pools)](PORTING-MATRIX.md)**  
> **Project Scope & Compliance**: **Bringing HarmonyOS to more devices.** PaeoniaOS is **not a standalone operating system**; it is an open-source project porting HarmonyOS & OpenHarmony to non-native hardware (BSP, verification, recovery, and tooling). Currently under active development with zero proprietary firmware or prebuilt commercial images hosted; see [`LEGAL.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.md).

---

## 1. Registered Devices

| Vendor | Codename | Model | Form Factor | SoC | Stage | Hardware Matrix | Repositories | Manifest |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Xiaomi** | `dijun` | **Xiaomi 15S Pro** | `phone` | `xiaomi-xring-o1` | **Stage 3 (Hardware Adaptation; Day-0 `SELinux Enforcing=1` Verified)** | [Hardware Matrix](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp/blob/main/profiles/xiaomi/dijun/HARDWARE.md)<br>[Device Docs](https://paeoniaos.com/devices/xiaomi-dijun) | [`xiaomi-xring-o1-bsp`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp)<br>[`xiaomi-xring-o1-kernel`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-kernel) | [`devices/xiaomi/dijun/`](devices/xiaomi/dijun/) |

> **Verification Status Note**: `dijun` (`Xiaomi 15S Pro`, `XRING O1`) has verified **Day-0 `SELinux Enforcing=1`** on real hardware (`neverallow == 0`, zero actionable runtime AVC denials). See [Xiaomi 15S Pro Device Docs](https://paeoniaos.com/devices/xiaomi-dijun).

### Active Bring-up & Full Porting Matrix

- **Full Active Roster (9 Chipsets / 12 Confirmed Devices + 3 Pending + 3 Shared Pools)**: See **[`PORTING-MATRIX.md`](PORTING-MATRIX.md)** (Chinese: [`PORTING-MATRIX.zh-CN.md`](PORTING-MATRIX.zh-CN.md)) for the complete 2+2 repository links, stages, silicon teams, and cross-silicon reuse pool claim guide.
- **Huawei Qingyun L420x** (`laptop`, `hisilicon-charlotte`, **Stage 1: Minimal Boot**): Stage 1 sources are published in [`hisilicon-charlotte-bsp`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-bsp) and [`hisilicon-charlotte-kernel`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-kernel) (stock unmodified UOS `5.10.97-arm64-desktop-full` kernel + empty patch series + optional `ion_compat.c`; `drm-query`/DRM splash/CPU software desktop render live frames; Ethernet SSH/SCP primary; `/dev/sdd7` data partition; native OpenHarmony desktop blocked at `SA10` visibility; `GPU/HVGR: Not started`; GPL-3.0-derived HDI VDI excluded by license boundary). Board manifest registration under `devices/huawei/qingyun-l420x/` is pending.

---

## 2. Directory Hierarchy Standard

Every registered device receives a two-level directory **`devices/<vendor>/<codename>/`** containing:
- `device.yaml` — Declarative device manifest validated against [`PaeoniaOS/builder/schemas/device.schema.json`](https://github.com/PaeoniaOS/builder/blob/main/schemas/device.schema.json), including `soc.bsp_repo`, `soc.kernel_repo`, `soc.bsp_profile`, optional `soc.device_overlay_repo`, `kernel.dtbo_target`, and `compatibility` minimum versions.
- `capabilities.json` — Hardware capability toggles consumed by `PaeoniaOS/core/device-parts/control-center`.
- `tier0-preload.txt` — Hot shared library list kept uncompressed (`>= 64 KiB` hot code) under the unified 16-worker EROFS profile.
- `README.md` & `README.zh-CN.md` — Bilingual device summary, hardware-matrix link, and local validation commands.

### Adding a Sibling Device on an Existing SoC

Multiple devices sharing the same SoC **each get their own directory** here (`devices/<vendor>/<codename>/`) while pointing to the shared `PaeoniaOS-Devices/<vendor>-<soc>-bsp` (via distinct `bsp_profile` or optional `device_overlay_repo`) and `PaeoniaOS-Devices/<vendor>-<soc>-kernel` (via distinct `dtbo_target`).

---

## 3. Quick Start (Local Registry Validation)

```bash
python3 scripts/validate_registry.py
```

---

## 4. Related Repositories

- **Official Documentation Portal**: [Supported Devices Portal](https://paeoniaos.com/devices/) and [Xiaomi 15S Pro (`dijun`)](https://paeoniaos.com/devices/xiaomi-dijun)
- **Recipe Schema & Porting Guidelines**: [`PaeoniaOS/builder`](https://github.com/PaeoniaOS/builder) and [`DEVICE-GUIDELINES.md`](https://github.com/PaeoniaOS/.github/blob/main/DEVICE-GUIDELINES.md)
- **Silicon Porting Repositories**: [`PaeoniaOS-Devices/.github`](https://github.com/PaeoniaOS-Devices/.github), [`PaeoniaOS-Devices/xiaomi-xring-o1-bsp`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp), and [`PaeoniaOS-Devices/xiaomi-xring-o1-kernel`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-kernel)

---

## 5. License & Compliance

- Licensed under the [Apache License, Version 2.0](LICENSE).
- **Compliance & Contributing**: Source and configuration only (zero proprietary binaries); commits require DCO 1.1 sign-off (`git commit -s`); run `python3 scripts/check_hygiene.py` before opening a PR. See [`LEGAL.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.md) and [`CONTRIBUTING.md`](https://github.com/PaeoniaOS/.github/blob/main/CONTRIBUTING.md).
- **Non-Affiliation**: PaeoniaOS is not a standalone operating system; it is an independent open-source project porting HarmonyOS & OpenHarmony to non-native hardware, not affiliated with any silicon or device vendor; brand names are used solely for hardware compatibility identification.
