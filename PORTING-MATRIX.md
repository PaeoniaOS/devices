**English** | [简体中文](PORTING-MATRIX.zh-CN.md)

# PaeoniaOS Active Porting Matrix (11 Chipsets / 15 Devices)

PaeoniaOS ports HarmonyOS and OpenHarmony to non-native hardware (not a standalone OS). Every device uses the `2+2` repository layout (`<vendor>-<soc>-{bsp,kernel}` + `<brand>-<codename>-{overlay,firmware}`). Private incubation and permanent-private firmware repos are rendered in inline code only (zero public 404 links). See [`TEAM-GOVERNANCE.md`][gov] and [`LEGAL.md`][legal].

## 1. Actively Maintained Hardware (2 Devices)

| Device (`Codename`) | SoC | Stage | Public Repos |
| :--- | :--- | :--- | :--- |
| Xiaomi 15S Pro (`dijun`) | `XRING O1` | `Stage 3` | [xring-bsp][x-bsp], [xring-kern][x-kern], [manifest][m-dijun] |
| Qingyun L420x (`qingyun-l420x`) | `Kirin 9000C` | `Stage 1` | [charlotte-bsp][h-bsp], [charlotte-kern][h-kern] |

## 2. Community & Incubating Devices (13 Devices)

| Device (`Codename`) | SoC | Stage | Maintainer |
| :--- | :--- | :--- | :--- |
| Xiaomi Pad 7 Ultra (`jinghu`) | `XRING O1` | `Incubating` | `@wfqefwqf`, `@ayyy7128`, `@Lw5959` |
| Xiaomi Pad 7S Pro (`violin`) | `XRING O1` | `Incubating` | `@ChaYeWuu` |
| iPhone 6s / 6s Plus (`snowcastle`) | `Apple A9` | `Stage 1-2` | `@NanoTurtle1145` |
| OPPO R11s (`r11s`) | `SDM660` | `Incubating` | `@NanoTurtle1145` |
| OnePlus Pad 3 Pro (`opd2513`) | `SM8850` | `Incubating` | `@ljlVink` |
| Honor WIN (`aap-an00`) | `SM8850` | `Incubating` | `@Moss37` |
| Xiaomi 15 (`dada`) | `SM8750` | `Incubating` | `@Tiu000` |
| Xiaomi Pad 6S Pro (`sheng`) | `SM8550` | `Incubating` | `@Mark8924` |
| Huawei MatePad 11 (`dby-w09`) | `SM8250` | `Incubating` | `@UBC2008` |
| Xiaomi Pad 5 Pro (`elish`) | `SM8250-AC` | `Incubating` | `@Lw5959` |
| Redmi Note 10 Pro 5G (`chopin`) | `MT6891` | `Incubating` | `@Dream-s-Wang` |
| Moto G54 5G (`cancunf`) | `MT6855` | `Incubating` | `@Cookie222333` |
| Mi TV Master 77 (`tschick`) | `MT5895` | `Stage 0` | `@Hi-Jiajun` |

## 3. Device Notes & `2+2` Repository Details

- **`xiaomi/dijun`** (`phone`, `@Hi-Jiajun`): Stage 3 hardware adaptation on Linux `6.18.67-4k` LTS with Day-0 `SELinux Enforcing=1` verified (`neverallow == 0`); private `xiaomi-dijun-overlay`, permanent-private `xiaomi-dijun-firmware`.
- **`huawei/qingyun-l420x`** (`laptop`, `@echx9`): Stage 1 minimal boot on unmodified stock UOS `5.10.97` kernel with CPU/DRM live frames and Ethernet SSH; native OHOS desktop blocked at `SA10`; GPU/HVGR not started; private `huawei-qingyun-l420x-overlay`, permanent-private `huawei-qingyun-l420x-firmware`.
- **`xiaomi/jinghu`** (`tablet`): Hardware-verified on Slot-A for standalone boot, `3200x2136@120Hz` SceneBoard desktop, `120Hz` THP touch, `hdcd`, and persistent `o80_data_a`; Wi-Fi/audio/Enforcing pending. Shares public `xiaomi-xring-o1-{bsp,kernel}` with private `xiaomi-jinghu-{overlay,firmware}`.
- **`xiaomi/violin`** (`tablet`): Shares public `xiaomi-xring-o1-{bsp,kernel}` with private `xiaomi-violin-{overlay,firmware}`.
- **`apple/snowcastle`** (`phone`, Apple A9 `S8000`/`S8003`): Boots OHOS 7.0 desktop on 16 KiB-page mainline Linux with experimental PowerVR Vulkan; private `apple-a9-{bsp,kernel}` and `apple-snowcastle-{overlay,firmware}`.
- **`oppo/r11s`** (`phone`, SDM660): Mainline Linux + `edk2-msm` UEFI base ready, Freedreno `FD5xx` in progress; private `qualcomm-sdm660-{bsp,kernel}` and `oppo-r11s-{overlay,firmware}`.
- **Qualcomm incubating boards** (`oneplus/opd2513`, `honor/aap-an00`, `xiaomi/dada`, `xiaomi/sheng`, `huawei/dby-w09`, `xiaomi/elish`): Private `qualcomm-{sm8850,sm8750,sm8550,sm8250}-{bsp,kernel}` and `<brand>-<codename>-{overlay,firmware}` sharing private `PaeoniaOS-Devices/qualcomm-common`.
- **`xiaomi/chopin`** (`phone`, Redmi Note 10 Pro 5G China 5G edition, MT6891 Dimensity 1100): Private `mediatek-mt6891-{bsp,kernel}` and `xiaomi-chopin-{overlay,firmware}`.
- **`motorola/cancunf`** (`phone`, MT6855 Dimensity 7020): Private `mediatek-mt6855-{bsp,kernel}` and `motorola-cancunf-{overlay,firmware}`.
- **`xiaomi/tschick`** (`tv`, Xiaomi Mi TV Master 77 OLED / `L77M7-Z1`, MT5895 Mali-G52 Bifrost v7): Stage 0 incubation targeting Linux 6.18 LTS + mainline `drm/panfrost` + Mesa PanVK / ANGLE-on-PanVK; private `mediatek-mt5895-{bsp,kernel}` and `xiaomi-tschick-{overlay,firmware}`.
- **Member read access**: All porting members of `PaeoniaOS-Devices` hold read-only `triage` access across private incubation repositories; external developers keep full autonomy over code migration and Git authorship.

## 4. Candidate Devices Pending Verification

| Codename | Device Model | SoC | Status |
| :--- | :--- | :--- | :--- |
| `fuxi` | Xiaomi 13 | `SM8550` | Bootstrap profile reserved; awaiting maintainer |
| `gaokun` | Huawei MateBook E Go | `SC8280XP` | Mainline Linux + Vulkan (`@SZTMBABY`); pending intake |

## 5. Three Cross-Silicon Shared Reuse Pools

| Shared Pool | Visibility & License | Scope |
| :--- | :--- | :--- |
| [`ohos-kernel-drivers`][kdrv] | Public (`GPL-2.0-only`, `RFC scaffold`) | Planned OHOS kernel drivers & Kconfigs (no code yet) |
| [`mesa-ohos`][mesa] | Public (`MIT`, `RFC scaffold`) | Planned Mesa WSI & GPU recipes (no code yet) |
| `qualcomm-common` | Private (`Apache-2.0`) | Shared Qualcomm `qrtr-glink`, `audio-spf`, `fastrpc`, `wcn` |

### Claiming a Shared Module

1. Open a [Shared Module Claim / RFC][rfc] before coding to prevent duplicate effort.
2. Align interfaces with the pool maintainers and submit clean-source DCO 1.1 (`git commit -s`) PRs.

[gov]: https://github.com/PaeoniaOS-Devices/.github/blob/main/TEAM-GOVERNANCE.md
[legal]: https://github.com/PaeoniaOS/.github/blob/main/LEGAL.md
[x-bsp]: https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp
[x-kern]: https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-kernel
[h-bsp]: https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-bsp
[h-kern]: https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-kernel
[m-dijun]: devices/xiaomi/dijun/
[kdrv]: https://github.com/PaeoniaOS/ohos-kernel-drivers
[mesa]: https://github.com/PaeoniaOS/mesa-ohos
[rfc]: https://github.com/PaeoniaOS/.github/issues/new?template=shared_module_rfc.yml
