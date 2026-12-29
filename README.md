**English** | [简体中文](README.zh-CN.md)

<p align="center">
  <img src="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/paeonia-icon.svg" width="68" height="68" alt="PaeoniaOS Emblem" />
</p>

<h1 align="center">PaeoniaOS/devices</h1>

<p align="center">
  Declarative device manifests and the active porting registry for HarmonyOS &amp; OpenHarmony hardware bring-up
</p>

<p align="center">
  <a href="https://github.com/PaeoniaOS/devices/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/PaeoniaOS/devices/actions/workflows/ci.yml/badge.svg" /></a>
  <a href="LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/badge/License-Apache--2.0-23644C" /></a>
  <a href="https://paeoniaos.com/devices/"><img alt="Docs" src="https://img.shields.io/badge/Docs-paeoniaos.com-D62846" /></a>
</p>

<p align="center">
  <a href="PORTING-MATRIX.md">Porting Matrix</a> |
  <a href="https://paeoniaos.com/devices/">Device Portal</a> |
  <a href="https://paeoniaos.com/devices/manifest-schema">Manifest Schema</a> |
  <a href="https://github.com/PaeoniaOS/PaeoniaOS">Hub Repo</a> |
  <a href="https://github.com/PaeoniaOS-Devices">PaeoniaOS-Devices</a>
</p>

> [!NOTE]
> PaeoniaOS is **not a standalone operating system** or distribution. This repository stores pure-text manifests and capability flags only (zero proprietary firmware or commercial images). See [`PaeoniaOS/.github/LEGAL.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.md).

## `2+2` Porting Layout

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/diagrams/porting-2plus2-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/diagrams/porting-2plus2-light.svg" />
    <img src="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/diagrams/porting-2plus2-light.svg" alt="PaeoniaOS 2+2 Porting Architecture and Workspace Workflow" width="100%" />
  </picture>
</p>

## Registered Devices

| Device | Codename | Form | SoC | Status | Repositories & Manifest |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Xiaomi 15S Pro | `dijun` | `phone` | `xiaomi-xring-o1` | Stage 3 hardware bring-up with Day-0 `SELinux Enforcing=1` | [`xiaomi-xring-o1-bsp`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp) / [`xiaomi-xring-o1-kernel`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-kernel) / [`devices/xiaomi/dijun/`](devices/xiaomi/dijun/) |
| Huawei MatePad Air 2024 (Soft Light Edition) | `bky-w20n` | `tablet` | `hisilicon-charlotte` | Stage 3 hardware adaptation (dual-track `6.18.67-lts` / `5.10.43 #20` + native `SLG .130` V2.5 `Enforcing`, camera Stage 2 pending) | [`hisilicon-charlotte-bsp`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-bsp) / [`hisilicon-charlotte-kernel`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-kernel) / [`devices/huawei/bky-w20n/`](devices/huawei/bky-w20n/) |

> [!TIP]
> Browse the full active roster across 10 chipsets, 14 confirmed devices, and shared reuse pools in [`PORTING-MATRIX.md`](PORTING-MATRIX.md) ([简体中文](PORTING-MATRIX.zh-CN.md)). `Huawei Qingyun L420x` (`hisilicon-charlotte`, Stage 1 minimal boot with CPU/DRM live frames; native OHOS desktop blocked at `SA10`, GPU/HVGR not started) has public sources in [`hisilicon-charlotte-bsp`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-bsp) and [`hisilicon-charlotte-kernel`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-kernel), with manifest registration pending.

## Directory Layout

Each registered target lives in `devices/<vendor>/<codename>/`:

| File | Role |
| :--- | :--- |
| `device.yaml` | Declarative manifest validated against `device.schema.json`. |
| `capabilities.json` | Hardware capability flags read by `PaeoniaOS/core` `control-center`. |
| `tier0-preload.txt` | Hot shared libraries kept uncompressed under the 16-worker EROFS profile. |
| `README.md` / `README.zh-CN.md` | Bilingual board summary, hardware matrix link, and local checks. |

<details>
<summary>Multi-device SoC sharing &amp; manifest fields</summary>

- `device.yaml` is validated against [`PaeoniaOS/builder/schemas/device.schema.json`](https://github.com/PaeoniaOS/builder/blob/main/schemas/device.schema.json) and records `soc.bsp_repo`, `soc.kernel_repo`, `soc.bsp_profile`, optional `soc.device_overlay_repo`, `kernel.dtbo_target`, and `compatibility` pins.
- Sibling devices on the same chipset each get their own `devices/<vendor>/<codename>/` directory while sharing `PaeoniaOS-Devices/<vendor>-<soc>-{bsp,kernel}` through distinct `bsp_profile` or `device_overlay_repo` entries and `dtbo_target` overlays.
- `tier0-preload.txt` lists hot shared libraries (`>= 64 KiB` hot code) kept uncompressed in the 16-worker EROFS build profile.

</details>

## Local Validation

```bash
python3 scripts/validate_registry.py
python3 scripts/check_hygiene.py
```

## References & Credits

- Core upstream references: [OpenHarmony](https://www.openharmony.cn/) (`Apache-2.0`), [Linux Kernel Documentation](https://docs.kernel.org/) (`GPL-2.0-only`), and [Android Dynamic Partitions & `liblp`](https://source.android.com/docs/core/ota/dynamic_partitions/implement) (`Apache-2.0`)
- Partition & mainline bring-up tooling: [`erofs-utils`](https://git.kernel.org/pub/scm/linux/kernel/git/xiang/erofs-utils.git), [`edk2-msm` (Renegade Project)](https://github.com/edk2-porting/edk2-msm), [Xiaomi Kernel OpenSource (MiCode)](https://github.com/MiCode/Xiaomi_Kernel_OpenSource), and [Huawei Open Source Release Center](https://consumer.huawei.com/en/opensource/)
- Full upstream catalog: [paeoniaos.com/community/references](https://paeoniaos.com/community/references)

## Links & License

- Entry hub & docs: [`PaeoniaOS/PaeoniaOS`](https://github.com/PaeoniaOS/PaeoniaOS) | [`paeoniaos.com/devices/`](https://paeoniaos.com/devices/) | [`PaeoniaOS/builder`](https://github.com/PaeoniaOS/builder) | [`DEVICE-GUIDELINES.md`](https://github.com/PaeoniaOS/.github/blob/main/DEVICE-GUIDELINES.md)
- License & contributing: [Apache-2.0](LICENSE). Commits require DCO 1.1 sign-off (`git commit -s`); see [`CONTRIBUTING.md`](https://github.com/PaeoniaOS/.github/blob/main/CONTRIBUTING.md). Independent open-source project, unaffiliated with any hardware vendor.
