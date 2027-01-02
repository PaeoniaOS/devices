[English](PORTING-MATRIX.md) | **简体中文**

<!-- Generated from catalog/devices.json by scripts/render_porting_matrix.py. Do not edit manually. -->

# PaeoniaOS 全员在研设备花名册（11 大芯片组 / 15 台确认机型）

PaeoniaOS 将 HarmonyOS 与 OpenHarmony 移植到非原生硬件（并非独立操作系统）。每台设备均采用 `2+2` 仓库分层（`<芯片厂商>-<芯片>-{bsp,kernel}` + `<品牌>-<代号>-{overlay,firmware}`）。私有孵化仓与永久私有固件仓一律仅以行内代码标注（零外网 404 链接）。权威数据源：[`catalog/devices.json`](catalog/devices.json)，治理与合规详见 [`TEAM-GOVERNANCE.zh-CN.md`](https://github.com/PaeoniaOS-Devices/.github/blob/main/TEAM-GOVERNANCE.zh-CN.md) 与 [`LEGAL.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.zh-CN.md)。

## 1. 主力实机维护（2 台）

| 机型（代号） | 芯片平台 | 阶段 | 公开仓库 |
| :--- | :--- | :--- | :--- |
| 小米 15S Pro（`dijun`） | `XRING O1` | `Stage 3` | [`xiaomi-xring-o1-bsp`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp)、[`xiaomi-xring-o1-kernel`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-kernel)、[清单](devices/xiaomi/dijun/) |
| 华为擎云 L420x（`qingyun-l420x`） | `Kirin 9000C` | `Stage 1` | [`hisilicon-charlotte-bsp`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-bsp)、[`hisilicon-charlotte-kernel`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-kernel) |

## 2. 社区与孵化设备（13 台）

| 机型（代号） | 芯片平台 | 阶段 | 维护者 |
| :--- | :--- | :--- | :--- |
| 小米平板 7 Ultra（`jinghu`） | `XRING O1` | `Stage 2（孵化）` | `@wfqefwqf`、`@ayyy7128`、`@Lw5959` |
| 小米平板 7S Pro 12.5（`violin`） | `XRING O1` | `私有孵化` | `@ChaYeWuu` |
| Apple iPhone 6s / 6s Plus（`snowcastle`） | `Apple A9` | `Stage 1-2` | `@NanoTurtle1145` |
| 一加平板 3 Pro（`opd2513`） | `SM8850` | `私有孵化` | `@ljlVink` |
| 荣耀 WIN（`aap-an00`） | `SM8850` | `私有孵化` | `@Moss37` |
| 小米 15（`dada`） | `SM8750` | `私有孵化` | `@Tiu000` |
| 小米平板 6S Pro 12.4（`sheng`） | `SM8550` | `私有孵化` | `@Mark8924` |
| 华为 MatePad 11（`dby-w09`） | `SM8250` | `私有孵化` | `@UBC2008` |
| 小米平板 5 Pro（`elish`） | `SM8250-AC` | `私有孵化` | `@Lw5959` |
| OPPO R11s（`r11s`） | `SDM660` | `私有孵化` | `@NanoTurtle1145` |
| 红米 Note 10 Pro 5G（`chopin`） | `MT6891` | `私有孵化` | `@Dream-s-Wang` |
| 摩托罗拉 Moto G54 5G（`cancunf`） | `MT6855` | `私有孵化` | `@Cookie222333` |
| 小米电视大师 77 英寸 OLED（L77M7-Z1）（`tschick`） | `MT5895` | `Stage 0` | `@Hi-Jiajun` |

## 3. 各机型实况与 `2+2` 仓库明细（Notes）

- **`xiaomi/dijun`**（`phone`，`@Hi-Jiajun`）：BSP 与 Linux 6.18 内核栈已公开；真机验证 Day-0 SELinux Enforcing=1 且零 neverallow 冲突。仓库分层：BSP [`xiaomi-xring-o1-bsp`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp)、内核 [`xiaomi-xring-o1-kernel`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-kernel)、覆盖层 `xiaomi-dijun-overlay`、永久私有固件 `xiaomi-dijun-firmware`。
- **`xiaomi/jinghu`**（`tablet`，`@wfqefwqf`、`@ayyy7128`、`@Lw5959`）：Slot-A 真机已验离电启动、3200x2136@120Hz SceneBoard 桌面、120Hz Goodix GT7997F THP 触控、hdcd USB 调试与 4512 MiB 持久化 o80_data_a；Wi-Fi（MT6639）、八扬声器音频与 SELinux Enforcing 待适配。共享公开 XRING O1 BSP 与内核。仓库分层：BSP [`xiaomi-xring-o1-bsp`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp)、内核 [`xiaomi-xring-o1-kernel`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-kernel)、覆盖层 `xiaomi-jinghu-overlay`、永久私有固件 `xiaomi-jinghu-firmware`。
- **`xiaomi/violin`**（`tablet`，`@ChaYeWuu`）：共享公开 XRING O1 BSP 与内核仓库；板级覆盖层处于私有孵化期。仓库分层：BSP [`xiaomi-xring-o1-bsp`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp)、内核 [`xiaomi-xring-o1-kernel`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-kernel)、覆盖层 `xiaomi-violin-overlay`、永久私有固件 `xiaomi-violin-firmware`。
- **`huawei/qingyun-l420x`**（`laptop`，`@echx9`）：基于原厂桌面内核实现 Stage 1 CPU/DRM 实时帧输出；原生 OHOS 桌面当前受阻于 SA10；GPU/HVGR 尚未启动。仓库分层：BSP [`hisilicon-charlotte-bsp`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-bsp)、内核 [`hisilicon-charlotte-kernel`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-kernel)、覆盖层 `huawei-qingyun-l420x-overlay`、永久私有固件 `huawei-qingyun-l420x-firmware`。
- **`apple/snowcastle`**（`phone`，`@NanoTurtle1145`）：16K 页主线 Linux 内核已在真机点亮 OpenHarmony 桌面并验证实验性 Mesa PowerVR Vulkan 加速，正在私有孵化仓整备中。仓库分层：BSP `apple-a9-bsp`、内核 `apple-a9-kernel`、覆盖层 `apple-snowcastle-overlay`、永久私有固件 `apple-snowcastle-firmware`。
- **`oneplus/opd2513`**（`tablet`，`@ljlVink`）：SM8850 芯片组工作区已就绪，共享 qualcomm-common 跨代高通用户态复用池。仓库分层：BSP `qualcomm-sm8850-bsp`、内核 `qualcomm-sm8850-kernel`、覆盖层 `oneplus-opd2513-overlay`、永久私有固件 `oneplus-opd2513-firmware`；共享私有 `PaeoniaOS-Devices/qualcomm-common`。
- **`honor/aap-an00`**（`phone`，`@Moss37`）：SM8850 芯片组工作区已就绪，共享 qualcomm-common 跨代高通用户态复用池。仓库分层：BSP `qualcomm-sm8850-bsp`、内核 `qualcomm-sm8850-kernel`、覆盖层 `honor-aap-an00-overlay`、永久私有固件 `honor-aap-an00-firmware`；共享私有 `PaeoniaOS-Devices/qualcomm-common`。
- **`xiaomi/dada`**（`phone`，`@Tiu000`）：SM8750 芯片组工作区已就绪，共享 qualcomm-common 跨代高通用户态复用池。仓库分层：BSP `qualcomm-sm8750-bsp`、内核 `qualcomm-sm8750-kernel`、覆盖层 `xiaomi-dada-overlay`、永久私有固件 `xiaomi-dada-firmware`；共享私有 `PaeoniaOS-Devices/qualcomm-common`。
- **`xiaomi/sheng`**（`tablet`，`@Mark8924`）：SM8550 芯片组工作区已就绪，共享 qualcomm-common 跨代高通用户态复用池。仓库分层：BSP `qualcomm-sm8550-bsp`、内核 `qualcomm-sm8550-kernel`、覆盖层 `xiaomi-sheng-overlay`、永久私有固件 `xiaomi-sheng-firmware`；共享私有 `PaeoniaOS-Devices/qualcomm-common`。
- **`huawei/dby-w09`**（`tablet`，`@UBC2008`）：SM8250 芯片组工作区已就绪，共享 qualcomm-common 跨代高通用户态复用池。仓库分层：BSP `qualcomm-sm8250-bsp`、内核 `qualcomm-sm8250-kernel`、覆盖层 `huawei-dby-w09-overlay`、永久私有固件 `huawei-dby-w09-firmware`；共享私有 `PaeoniaOS-Devices/qualcomm-common`。
- **`xiaomi/elish`**（`tablet`，`@Lw5959`）：SM8250-AC 芯片组工作区已就绪，共享 qualcomm-common 跨代高通用户态复用池。仓库分层：BSP `qualcomm-sm8250-bsp`、内核 `qualcomm-sm8250-kernel`、覆盖层 `xiaomi-elish-overlay`、永久私有固件 `xiaomi-elish-firmware`；共享私有 `PaeoniaOS-Devices/qualcomm-common`。
- **`oppo/r11s`**（`phone`，`@NanoTurtle1145`）：主线 Linux 与 edk2-msm UEFI 引导环境已就绪，共享 qualcomm-common 与 Mesa Freedreno FD5xx 图形协同轨。仓库分层：BSP `qualcomm-sdm660-bsp`、内核 `qualcomm-sdm660-kernel`、覆盖层 `oppo-r11s-overlay`、永久私有固件 `oppo-r11s-firmware`；共享私有 `PaeoniaOS-Devices/qualcomm-common`。
- **`xiaomi/chopin`**（`phone`，`@Dream-s-Wang`）：红米 Note 10 Pro 5G 国行版 MT6891 芯片组工作区已就绪，处于私有孵化阶段。仓库分层：BSP `mediatek-mt6891-bsp`、内核 `mediatek-mt6891-kernel`、覆盖层 `xiaomi-chopin-overlay`、永久私有固件 `xiaomi-chopin-firmware`。
- **`motorola/cancunf`**（`phone`，`@Cookie222333`）：MT6855 芯片组工作区已就绪，处于私有孵化阶段。仓库分层：BSP `mediatek-mt6855-bsp`、内核 `mediatek-mt6855-kernel`、覆盖层 `motorola-cancunf-overlay`、永久私有固件 `motorola-cancunf-firmware`。
- **`xiaomi/tschick`**（`tv`，`@Hi-Jiajun`）：TV 形态 Stage 0 私有孵化起步，面向 HarmonyOS 7.0 / OpenHarmony，采用 Linux 6.18 LTS、主线 drm/panfrost 与 Mesa PanVK / ANGLE-on-PanVK 路线。仓库分层：BSP `mediatek-mt5895-bsp`、内核 `mediatek-mt5895-kernel`、覆盖层 `xiaomi-tschick-overlay`、永久私有固件 `xiaomi-tschick-firmware`。
- **组织内互看权限**：`PaeoniaOS-Devices` 移植成员对全部私有孵化仓享有只读 `triage` 权限；外部开发者完全自主决定代码迁入节奏并保留原始 Git 署名。

## 4. 待核实候选机型

| 代号 | 机型名称 | 芯片平台 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `fuxi` | 小米 13 | `SM8550` | 已预留骨架目录，待确认活跃维护者 |
| `gaokun` | 华为 MateBook E Go | `SC8280XP` | 主线 Linux + Vulkan 探索（`@SZTMBABY`），待准入 |

## 5. 跨芯片公共复用池

| 公共复用池 | 可见性与许可 | 覆盖范围 |
| :--- | :--- | :--- |
| [`ohos-kernel-drivers`](https://github.com/PaeoniaOS/ohos-kernel-drivers) | 公开（`GPL-2.0-only`，`RFC 骨架`） | 规划 OHOS 通用内核驱动与 Kconfig（源码待合入） |
| [`mesa-ohos`](https://github.com/PaeoniaOS/mesa-ohos) | 公开（`MIT`，`RFC 骨架`） | 规划 Mesa WSI 与开源 GPU 配方（源码待合入） |
| `qualcomm-common` | 私有（`Apache-2.0`） | 高通共享 qrtr-glink、audio-spf、fastrpc、wcn |

### 跨芯片公共模块认领流程

1. 动工前提交 [跨芯片公共模块认领防撞卡（RFC）](https://github.com/PaeoniaOS/.github/issues/new?template=shared_module_rfc.yml)，避免重复实现。
2. 与目标池维护者对齐接口后，提交附带 DCO 1.1 签署（`git commit -s`）的纯源码 PR。
