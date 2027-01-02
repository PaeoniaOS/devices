**English** | [简体中文](PORTING-MATRIX.zh-CN.md)

<!-- Generated from catalog/devices.json by scripts/render_porting_matrix.py. Do not edit manually. -->

# PaeoniaOS Active Porting Matrix (11 Chipsets / 15 Devices)

PaeoniaOS ports HarmonyOS and OpenHarmony to non-native hardware (not a standalone OS). Every device uses the `2+2` repository layout (`<vendor>-<soc>-{bsp,kernel}` + `<brand>-<codename>-{overlay,firmware}`). Private incubation and permanent-private firmware repos are rendered in inline code only (zero public 404 links). Authoritative source: [`catalog/devices.json`](catalog/devices.json); see [`TEAM-GOVERNANCE.md`](https://github.com/PaeoniaOS-Devices/.github/blob/main/TEAM-GOVERNANCE.md) and [`LEGAL.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.md).

## 1. Actively Maintained Hardware (2 Devices)

| Device (`Codename`) | SoC | Stage | Public Repos |
| :--- | :--- | :--- | :--- |
| Xiaomi 15S Pro (`dijun`) | `XRING O1` | `Stage 3` | [`xiaomi-xring-o1-bsp`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp), [`xiaomi-xring-o1-kernel`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-kernel), [manifest](devices/xiaomi/dijun/) |
| Huawei Qingyun L420x (`qingyun-l420x`) | `Kirin 9000C` | `Stage 1` | [`hisilicon-charlotte-bsp`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-bsp), [`hisilicon-charlotte-kernel`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-kernel) |

## 2. Community & Incubating Devices (13 Devices)

| Device (`Codename`) | SoC | Stage | Maintainer |
| :--- | :--- | :--- | :--- |
| Xiaomi Pad 7 Ultra (`jinghu`) | `XRING O1` | `Stage 2 (inc.)` | `@wfqefwqf`, `@ayyy7128`, `@Lw5959` |
| Xiaomi Pad 7S Pro 12.5 (`violin`) | `XRING O1` | `Incubating` | `@ChaYeWuu` |
| Apple iPhone 6s / 6s Plus (`snowcastle`) | `Apple A9` | `Stage 1-2` | `@NanoTurtle1145` |
| OnePlus Pad 3 Pro (`opd2513`) | `SM8850` | `Incubating` | `@ljlVink` |
| Honor WIN (`aap-an00`) | `SM8850` | `Incubating` | `@Moss37` |
| Xiaomi 15 (`dada`) | `SM8750` | `Incubating` | `@Tiu000` |
| Xiaomi Pad 6S Pro 12.4 (`sheng`) | `SM8550` | `Incubating` | `@Mark8924` |
| Huawei MatePad 11 (`dby-w09`) | `SM8250` | `Incubating` | `@UBC2008` |
| Xiaomi Pad 5 Pro (`elish`) | `SM8250-AC` | `Incubating` | `@Lw5959` |
| OPPO R11s (`r11s`) | `SDM660` | `Incubating` | `@NanoTurtle1145` |
| Redmi Note 10 Pro 5G (`chopin`) | `MT6891` | `Incubating` | `@Dream-s-Wang` |
| Motorola Moto G54 5G (`cancunf`) | `MT6855` | `Incubating` | `@Cookie222333` |
| Xiaomi Mi TV Master 77 OLED (L77M7-Z1) (`tschick`) | `MT5895` | `Stage 0` | `@Hi-Jiajun` |

## 3. Device Notes & `2+2` Repository Details

- **`xiaomi/dijun`** (`phone`, `@Hi-Jiajun`): Public BSP and Linux 6.18 kernel stacks; Day-0 SELinux Enforcing=1 verified with zero neverallow violations. Repos: BSP [`xiaomi-xring-o1-bsp`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp), kernel [`xiaomi-xring-o1-kernel`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-kernel), overlay `xiaomi-dijun-overlay`, permanent-private firmware `xiaomi-dijun-firmware`.
- **`xiaomi/jinghu`** (`tablet`, `@wfqefwqf`, `@ayyy7128`, `@Lw5959`): Verified on Slot-A hardware: standalone boot, 3200x2136@120Hz SceneBoard desktop, 120Hz Goodix GT7997F THP touch, hdcd USB debugging, and 4512 MiB persistent o80_data_a; Wi-Fi (MT6639), 8-speaker audio, and SELinux Enforcing pending. Shares public XRING O1 BSP and kernel. Repos: BSP [`xiaomi-xring-o1-bsp`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp), kernel [`xiaomi-xring-o1-kernel`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-kernel), overlay `xiaomi-jinghu-overlay`, permanent-private firmware `xiaomi-jinghu-firmware`.
- **`xiaomi/violin`** (`tablet`, `@ChaYeWuu`): Shares public XRING O1 BSP and kernel repositories; board overlay incubating privately. Repos: BSP [`xiaomi-xring-o1-bsp`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp), kernel [`xiaomi-xring-o1-kernel`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-kernel), overlay `xiaomi-violin-overlay`, permanent-private firmware `xiaomi-violin-firmware`.
- **`huawei/qingyun-l420x`** (`laptop`, `@echx9`): Stage 1 CPU/DRM live frames on unmodified stock desktop kernel; native OHOS desktop blocked at SA10; GPU/HVGR not started. Repos: BSP [`hisilicon-charlotte-bsp`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-bsp), kernel [`hisilicon-charlotte-kernel`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-kernel), overlay `huawei-qingyun-l420x-overlay`, permanent-private firmware `huawei-qingyun-l420x-firmware`.
- **`apple/snowcastle`** (`phone`, `@NanoTurtle1145`): Boots OpenHarmony desktop on real hardware with 16 KiB-page mainline Linux kernel and experimental Mesa PowerVR Vulkan acceleration; migrating in private incubation. Repos: BSP `apple-a9-bsp`, kernel `apple-a9-kernel`, overlay `apple-snowcastle-overlay`, permanent-private firmware `apple-snowcastle-firmware`.
- **`oneplus/opd2513`** (`tablet`, `@ljlVink`): SM8850 silicon team workspace provisioned; shares qualcomm-common userspace reuse pool. Repos: BSP `qualcomm-sm8850-bsp`, kernel `qualcomm-sm8850-kernel`, overlay `oneplus-opd2513-overlay`, permanent-private firmware `oneplus-opd2513-firmware`; shares private `PaeoniaOS-Devices/qualcomm-common`.
- **`honor/aap-an00`** (`phone`, `@Moss37`): SM8850 silicon team workspace provisioned; shares qualcomm-common userspace reuse pool. Repos: BSP `qualcomm-sm8850-bsp`, kernel `qualcomm-sm8850-kernel`, overlay `honor-aap-an00-overlay`, permanent-private firmware `honor-aap-an00-firmware`; shares private `PaeoniaOS-Devices/qualcomm-common`.
- **`xiaomi/dada`** (`phone`, `@Tiu000`): SM8750 silicon team workspace provisioned; shares qualcomm-common userspace reuse pool. Repos: BSP `qualcomm-sm8750-bsp`, kernel `qualcomm-sm8750-kernel`, overlay `xiaomi-dada-overlay`, permanent-private firmware `xiaomi-dada-firmware`; shares private `PaeoniaOS-Devices/qualcomm-common`.
- **`xiaomi/sheng`** (`tablet`, `@Mark8924`): SM8550 silicon team workspace provisioned; shares qualcomm-common userspace reuse pool. Repos: BSP `qualcomm-sm8550-bsp`, kernel `qualcomm-sm8550-kernel`, overlay `xiaomi-sheng-overlay`, permanent-private firmware `xiaomi-sheng-firmware`; shares private `PaeoniaOS-Devices/qualcomm-common`.
- **`huawei/dby-w09`** (`tablet`, `@UBC2008`): SM8250 silicon team workspace provisioned; shares qualcomm-common userspace reuse pool. Repos: BSP `qualcomm-sm8250-bsp`, kernel `qualcomm-sm8250-kernel`, overlay `huawei-dby-w09-overlay`, permanent-private firmware `huawei-dby-w09-firmware`; shares private `PaeoniaOS-Devices/qualcomm-common`.
- **`xiaomi/elish`** (`tablet`, `@Lw5959`): SM8250-AC silicon team workspace provisioned; shares qualcomm-common userspace reuse pool. Repos: BSP `qualcomm-sm8250-bsp`, kernel `qualcomm-sm8250-kernel`, overlay `xiaomi-elish-overlay`, permanent-private firmware `xiaomi-elish-firmware`; shares private `PaeoniaOS-Devices/qualcomm-common`.
- **`oppo/r11s`** (`phone`, `@NanoTurtle1145`): Mainline Linux and edk2-msm UEFI foundation ready; shares qualcomm-common and Mesa Freedreno FD5xx collaboration track. Repos: BSP `qualcomm-sdm660-bsp`, kernel `qualcomm-sdm660-kernel`, overlay `oppo-r11s-overlay`, permanent-private firmware `oppo-r11s-firmware`; shares private `PaeoniaOS-Devices/qualcomm-common`.
- **`xiaomi/chopin`** (`phone`, `@Dream-s-Wang`): MT6891 silicon team workspace provisioned for Redmi Note 10 Pro 5G (China 5G edition); private incubation. Repos: BSP `mediatek-mt6891-bsp`, kernel `mediatek-mt6891-kernel`, overlay `xiaomi-chopin-overlay`, permanent-private firmware `xiaomi-chopin-firmware`.
- **`motorola/cancunf`** (`phone`, `@Cookie222333`): MT6855 silicon team workspace provisioned; private incubation. Repos: BSP `mediatek-mt6855-bsp`, kernel `mediatek-mt6855-kernel`, overlay `motorola-cancunf-overlay`, permanent-private firmware `motorola-cancunf-firmware`.
- **`xiaomi/tschick`** (`tv`, `@Hi-Jiajun`): TV form-factor Stage 0 incubation targeting HarmonyOS 7.0 / OpenHarmony over Linux 6.18 LTS, mainline drm/panfrost, and Mesa PanVK / ANGLE-on-PanVK. Repos: BSP `mediatek-mt5895-bsp`, kernel `mediatek-mt5895-kernel`, overlay `xiaomi-tschick-overlay`, permanent-private firmware `xiaomi-tschick-firmware`.
- **Member read access**: All porting members of `PaeoniaOS-Devices` hold read-only `triage` access across private incubation repositories; external developers keep full autonomy over code migration and Git authorship.

## 4. Candidate Devices Pending Verification

| Codename | Device Model | SoC | Status |
| :--- | :--- | :--- | :--- |
| `fuxi` | Xiaomi 13 | `SM8550` | Bootstrap profile reserved; awaiting maintainer |
| `gaokun` | Huawei MateBook E Go | `SC8280XP` | Mainline Linux + Vulkan (`@SZTMBABY`); pending intake |

## 5. Cross-Silicon Shared Reuse Pools

| Shared Pool | Visibility & License | Scope |
| :--- | :--- | :--- |
| [`ohos-kernel-drivers`](https://github.com/PaeoniaOS/ohos-kernel-drivers) | Public (`GPL-2.0-only`, `RFC scaffold`) | Planned OHOS kernel drivers & Kconfigs (no code yet) |
| [`mesa-ohos`](https://github.com/PaeoniaOS/mesa-ohos) | Public (`MIT`, `RFC scaffold`) | Planned Mesa WSI & GPU recipes (no code yet) |
| `qualcomm-common` | Private (`Apache-2.0`) | Shared Qualcomm qrtr-glink, audio-spf, fastrpc, wcn |

### Claiming a Shared Module

1. Open a [Shared Module Claim / RFC](https://github.com/PaeoniaOS/.github/issues/new?template=shared_module_rfc.yml) before coding to prevent duplicate effort.
2. Align interfaces with the pool maintainers and submit clean-source DCO 1.1 (`git commit -s`) PRs.
