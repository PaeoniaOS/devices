**English** | [简体中文](PORTING-MATRIX.zh-CN.md)

# PaeoniaOS Active Porting Matrix (7 Chipsets / 10 Confirmed Devices)

> **Project Scope & Compliance**: **Bringing HarmonyOS to more devices.** PaeoniaOS is an open-source community porting HarmonyOS and OpenHarmony to non-native hardware (not a standalone operating system). Every active device follows the **2+2 repository layout** (`<chip-vendor>-<soc>-{bsp,kernel}` + `<brand>-<codename>-{overlay,firmware}`). All `*-firmware` repositories remain **permanently Private** and are never eligible for public release; private incubation repositories are readable by all members of `@PaeoniaOS-Devices/team-all-porters` (`triage`) and require a zero-binary clean-history export before public graduation. See [`TEAM-GOVERNANCE.md`](https://github.com/PaeoniaOS-Devices/.github/blob/main/TEAM-GOVERNANCE.md) and [`LEGAL.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.md).

---

## 1. Confirmed Active Devices (7 Chipsets, 10 Devices)

| # | Chipset (`SoC`) | Device Model (`Codename`) | Form Factor | Current Stage | Silicon Team & Maintainers | 2+2 Repository Quartet (`PaeoniaOS-Devices`) |
| :---: | :--- | :--- | :---: | :--- | :--- | :--- |
| 1 | **Xiaomi `XRING O1`** | **Xiaomi 15S Pro** (`dijun`) | `phone` | **Stage 3** (Hardware Adaptation; Day-0 `SELinux Enforcing=1` Verified) | `team-xiaomi-xring-o1`<br>(`@Hi-Jiajun`) | BSP: [`xiaomi-xring-o1-bsp`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp) *(Public)*<br>Kernel: [`xiaomi-xring-o1-kernel`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-kernel) *(Public)*<br>Overlay: [`xiaomi-dijun-overlay`](https://github.com/PaeoniaOS-Devices/xiaomi-dijun-overlay) *(Private)*<br>Firmware: [`xiaomi-dijun-firmware`](https://github.com/PaeoniaOS-Devices/xiaomi-dijun-firmware) *(Permanent Private)* |
| 2 | **Xiaomi `XRING O1`** | **Xiaomi Pad 7 Ultra** (`jinghu`) | `tablet` | **Incubating** (Stage 0-1 Bring-up) | `team-xiaomi-xring-o1`<br>(`@wfqefwqf`, `@ayyy7128`, `@Lw5959`) | BSP: [`xiaomi-xring-o1-bsp`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp) *(Public)*<br>Kernel: [`xiaomi-xring-o1-kernel`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-kernel) *(Public)*<br>Overlay: [`xiaomi-jinghu-overlay`](https://github.com/PaeoniaOS-Devices/xiaomi-jinghu-overlay) *(Private)*<br>Firmware: [`xiaomi-jinghu-firmware`](https://github.com/PaeoniaOS-Devices/xiaomi-jinghu-firmware) *(Permanent Private)* |
| 3 | **HiSilicon `Kirin 9000C`** (`charlotte`) | **Huawei Qingyun L420x** (`qingyun-l420x`) | `laptop` | **Stage 1** (Minimal Boot; CPU/DRM Live Frames) | `team-hisilicon-charlotte`<br>(`@echx9`) | BSP: [`hisilicon-charlotte-bsp`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-bsp) *(Public)*<br>Kernel: [`hisilicon-charlotte-kernel`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-kernel) *(Public)*<br>Overlay: [`huawei-qingyun-l420x-overlay`](https://github.com/PaeoniaOS-Devices/huawei-qingyun-l420x-overlay) *(Private)*<br>Firmware: [`huawei-qingyun-l420x-firmware`](https://github.com/PaeoniaOS-Devices/huawei-qingyun-l420x-firmware) *(Permanent Private)* |
| 4 | **HiSilicon `Kirin T90`** (`charlotte`) | **Huawei MatePad Air 2024 (Soft Light Edition)** (`bky-w20n`) | `tablet` | **Incubating** (Private Bring-up) | `team-hisilicon-charlotte`<br>(`@ljlVink`, `@Hi-Jiajun`) | BSP: [`hisilicon-charlotte-bsp`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-bsp) *(Public)*<br>Kernel: [`hisilicon-charlotte-kernel`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-kernel) *(Public)*<br>Overlay: [`huawei-bky-w20n-overlay`](https://github.com/PaeoniaOS-Devices/huawei-bky-w20n-overlay) *(Private)*<br>Firmware: [`huawei-bky-w20n-firmware`](https://github.com/PaeoniaOS-Devices/huawei-bky-w20n-firmware) *(Permanent Private)* |
| 5 | **Qualcomm `SM8850`** (Snapdragon 8 Elite Gen 5) | **OnePlus Pad 3 Pro** (`opd2513`) | `tablet` | **Incubating** (Private Bring-up) | `team-qualcomm-sm8850`<br>(`@ljlVink`) | BSP: [`qualcomm-sm8850-bsp`](https://github.com/PaeoniaOS-Devices/qualcomm-sm8850-bsp) *(Private)*<br>Kernel: [`qualcomm-sm8850-kernel`](https://github.com/PaeoniaOS-Devices/qualcomm-sm8850-kernel) *(Private)*<br>Overlay: [`oneplus-opd2513-overlay`](https://github.com/PaeoniaOS-Devices/oneplus-opd2513-overlay) *(Private)*<br>Firmware: [`oneplus-opd2513-firmware`](https://github.com/PaeoniaOS-Devices/oneplus-opd2513-firmware) *(Permanent Private)* |
| 6 | **Qualcomm `SM8850`** (Snapdragon 8 Elite Gen 5) | **Honor WIN** (`aap-an00`) | `phone` | **Incubating** (Private Bring-up) | `team-qualcomm-sm8850`<br>(`@Moss37`) | BSP: [`qualcomm-sm8850-bsp`](https://github.com/PaeoniaOS-Devices/qualcomm-sm8850-bsp) *(Private)*<br>Kernel: [`qualcomm-sm8850-kernel`](https://github.com/PaeoniaOS-Devices/qualcomm-sm8850-kernel) *(Private)*<br>Overlay: [`honor-aap-an00-overlay`](https://github.com/PaeoniaOS-Devices/honor-aap-an00-overlay) *(Private)*<br>Firmware: [`honor-aap-an00-firmware`](https://github.com/PaeoniaOS-Devices/honor-aap-an00-firmware) *(Permanent Private)* |
| 7 | **Qualcomm `SM8550`** (Snapdragon 8 Gen 2) | **Xiaomi Pad 6S Pro 12.4** (`sheng`) | `tablet` | **Incubating** (Private Bring-up) | `team-qualcomm-sm8550`<br>(`@Mark8924`) | BSP: [`qualcomm-sm8550-bsp`](https://github.com/PaeoniaOS-Devices/qualcomm-sm8550-bsp) *(Private)*<br>Kernel: [`qualcomm-sm8550-kernel`](https://github.com/PaeoniaOS-Devices/qualcomm-sm8550-kernel) *(Private)*<br>Overlay: [`xiaomi-sheng-overlay`](https://github.com/PaeoniaOS-Devices/xiaomi-sheng-overlay) *(Private)*<br>Firmware: [`xiaomi-sheng-firmware`](https://github.com/PaeoniaOS-Devices/xiaomi-sheng-firmware) *(Permanent Private)* |
| 8 | **Qualcomm `SM8250`** (Snapdragon 865) | **Huawei MatePad 11** (`dby-w09`) | `tablet` | **Incubating** (Private Bring-up) | `team-qualcomm-sm8250`<br>(`@UBC2008`) | BSP: [`qualcomm-sm8250-bsp`](https://github.com/PaeoniaOS-Devices/qualcomm-sm8250-bsp) *(Private)*<br>Kernel: [`qualcomm-sm8250-kernel`](https://github.com/PaeoniaOS-Devices/qualcomm-sm8250-kernel) *(Private)*<br>Overlay: [`huawei-dby-w09-overlay`](https://github.com/PaeoniaOS-Devices/huawei-dby-w09-overlay) *(Private)*<br>Firmware: [`huawei-dby-w09-firmware`](https://github.com/PaeoniaOS-Devices/huawei-dby-w09-firmware) *(Permanent Private)* |
| 9 | **Qualcomm `SM8250-AC`** (Snapdragon 870) | **Xiaomi Pad 5 Pro** (`elish`) | `tablet` | **Incubating** (Private Bring-up) | `team-qualcomm-sm8250`<br>(`@Lw5959`) | BSP: [`qualcomm-sm8250-bsp`](https://github.com/PaeoniaOS-Devices/qualcomm-sm8250-bsp) *(Private)*<br>Kernel: [`qualcomm-sm8250-kernel`](https://github.com/PaeoniaOS-Devices/qualcomm-sm8250-kernel) *(Private)*<br>Overlay: [`xiaomi-elish-overlay`](https://github.com/PaeoniaOS-Devices/xiaomi-elish-overlay) *(Private)*<br>Firmware: [`xiaomi-elish-firmware`](https://github.com/PaeoniaOS-Devices/xiaomi-elish-firmware) *(Permanent Private)* |
| 10 | **MediaTek `MT6855`** (Dimensity 7020) | **Motorola Moto G54 5G** (`cancunf`) | `phone` | **Incubating** (Private Bring-up) | `team-mediatek-mt6855`<br>(`@Cookie222333`) | BSP: [`mediatek-mt6855-bsp`](https://github.com/PaeoniaOS-Devices/mediatek-mt6855-bsp) *(Private)*<br>Kernel: [`mediatek-mt6855-kernel`](https://github.com/PaeoniaOS-Devices/mediatek-mt6855-kernel) *(Private)*<br>Overlay: [`motorola-cancunf-overlay`](https://github.com/PaeoniaOS-Devices/motorola-cancunf-overlay) *(Private)*<br>Firmware: [`motorola-cancunf-firmware`](https://github.com/PaeoniaOS-Devices/motorola-cancunf-firmware) *(Permanent Private)* |

> **Note on Private Repository Links**: Private incubation and permanent firmware links are accessible to members of `PaeoniaOS-Devices` (`@PaeoniaOS-Devices/team-all-porters` holds read-only `triage` across all private repositories). External developers retain full autonomy over migrating code from their personal repositories.

---

## 2. Candidate Devices Pending Verification

The following devices have early research references or placeholder profiles and are pending active maintainer confirmation before provisioning full 2+2 repositories:

| Codename | Device Model | Silicon Family | Current Status |
| :--- | :--- | :--- | :--- |
| `fuxi` | **Xiaomi 13** | Qualcomm `SM8550` (Snapdragon 8 Gen 2) | Bootstrap profile reserved in `qualcomm-sm8550-{bsp,kernel}`; awaiting confirmed active maintainer and hardware logs. |
| `violin` | **Xiaomi Pad 7S Pro** | Xiaomi `XRING O1` | Referenced in XRING O1 UEFI / wireless research; awaiting dedicated device maintainer confirmation. |
| `gaokun` | **Huawei MateBook E Go** | Qualcomm Snapdragon 8cx Gen 3 (`SC8280XP`) | Active mainline Linux + Vulkan research (`@SZTMBABY`); awaiting OpenHarmony / HarmonyOS porting confirmation and silicon intake. |

---

## 3. Three Cross-Silicon Shared Reuse Pools & Claim Guide

To eliminate duplicated effort across silicon teams, shared infrastructure lives in three dedicated reuse pools (alongside [`PaeoniaOS/core`](https://github.com/PaeoniaOS/core) and [`PaeoniaOS/builder`](https://github.com/PaeoniaOS/builder)):

| Shared Pool | Visibility & License | Scope & Subdirectories | Maintainer Access |
| :--- | :--- | :--- | :--- |
| [`PaeoniaOS/ohos-kernel-drivers`](https://github.com/PaeoniaOS/ohos-kernel-drivers) | Public (`GPL-2.0-only`) | Cross-silicon OHOS kernel drivers & Kconfig fragments: `accesstokenid/`, `ashmem/`, `ion-compat/`, `configs/{5.10,6.6,6.12,6.18}/`. | `team-core-maintainers` (`maintain`), `team-device-maintainers` (`triage`) |
| [`PaeoniaOS/mesa-ohos`](https://github.com/PaeoniaOS/mesa-ohos) | Public (`MIT`) | Cross-silicon Mesa 3D OpenHarmony WSI & GPU recipes: `wsi-ohos/`, `turnip/`, `panvk/`, `venus/`, `icd/`, `scripts/`. | `team-core-maintainers` (`maintain`), `team-device-maintainers` (`triage`) |
| [`PaeoniaOS-Devices/qualcomm-common`](https://github.com/PaeoniaOS-Devices/qualcomm-common) | Private incubation (`Apache-2.0`) | Cross-generation Qualcomm shared userspace adaptation: `qrtr-glink/`, `audio-spf/`, `fastrpc/`, `wcn-connectivity/`. | `team-qualcomm-sm8250`, `team-qualcomm-sm8550`, `team-qualcomm-sm8850` (`maintain`); `team-all-porters` (`triage`) |

### How to Claim a Shared Module (Avoid Duplicate Effort)

1. Open a lightweight [Shared Module Claim / RFC](https://github.com/PaeoniaOS/.github/issues/new?template=shared_module_rfc.yml) in `PaeoniaOS/.github` stating the module name, target SoCs, license, and target shared pool.
2. Coordinate with maintainers of the target pool before writing code so sibling silicon teams can reuse your interfaces from Day 1.
3. Submit clean-source PRs with DCO 1.1 sign-off (`git commit -s`) and full original Git authorship.
