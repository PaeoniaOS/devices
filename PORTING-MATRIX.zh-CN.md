[English](PORTING-MATRIX.md) | **简体中文**

# PaeoniaOS 全员在研设备花名册（10 大芯片组 / 14 台确认在研机型）

> **项目定位与合规红线**：**把鸿蒙带到更多设备。** PaeoniaOS 是将 HarmonyOS 与 OpenHarmony 移植到非原生硬件的开源社区（并非独立操作系统）。每台确认在研机型均配备 **2+2 标准四件套仓库**（`<芯片厂商>-<芯片>-{bsp,kernel}` + `<品牌>-<代号>-{overlay,firmware}`）。全部 `*-firmware` 仓库**永久保持私有**且永不翻公；`PaeoniaOS-Devices` 内全部私仓均向 `@PaeoniaOS-Devices/team-all-porters` 开放只读 `triage` 互看，私有源码仓毕业转公前须经零二进制干净历史脱敏导出。详见 [`TEAM-GOVERNANCE.zh-CN.md`](https://github.com/PaeoniaOS-Devices/.github/blob/main/TEAM-GOVERNANCE.zh-CN.md) 与 [`LEGAL.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.zh-CN.md)。

---

## 1. 确认在研机型总表（10 大芯片组 / 14 台设备）

| 序号 | 芯片平台（`SoC`） | 机型名称（代号） | 形态 | 当前阶段 | 负责团队与维护者 | 2+2 四件套仓库链接（`PaeoniaOS-Devices`） |
| :---: | :--- | :--- | :---: | :--- | :--- | :--- |
| 1 | **小米玄戒 `XRING O1`** | **小米 15S Pro**（`dijun`） | `phone` | **Stage 3**（硬件适配中；已实机验证 Day-0 `SELinux Enforcing=1`） | `team-xiaomi-xring-o1`<br>（`@Hi-Jiajun`） | BSP：[`xiaomi-xring-o1-bsp`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp)（公开）<br>Kernel：[`xiaomi-xring-o1-kernel`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-kernel)（公开）<br>Overlay：[`xiaomi-dijun-overlay`](https://github.com/PaeoniaOS-Devices/xiaomi-dijun-overlay)（私有孵化）<br>Firmware：[`xiaomi-dijun-firmware`](https://github.com/PaeoniaOS-Devices/xiaomi-dijun-firmware)（永久私有） |
| 2 | **小米玄戒 `XRING O1`** | **小米平板 7 Ultra**（`jinghu`） | `tablet` | **私有孵化**（已实机验证拔线独立开机、`3200x2136@120Hz` SceneBoard 桌面、`120Hz` THP 触控、`hdcd` 与持久化 `o80_data_a`；Wi-Fi/音频/Enforcing 待适配） | `team-xiaomi-xring-o1`<br>（`@wfqefwqf`、`@ayyy7128`、`@Lw5959`） | BSP：[`xiaomi-xring-o1-bsp`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp)（公开）<br>Kernel：[`xiaomi-xring-o1-kernel`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-kernel)（公开）<br>Overlay：[`xiaomi-jinghu-overlay`](https://github.com/PaeoniaOS-Devices/xiaomi-jinghu-overlay)（私有孵化）<br>Firmware：[`xiaomi-jinghu-firmware`](https://github.com/PaeoniaOS-Devices/xiaomi-jinghu-firmware)（永久私有） |
| 3 | **海思麒麟 `Kirin 9000C`**（`charlotte`） | **华为擎云 L420x**（`qingyun-l420x`） | `laptop` | **Stage 1**（基础可启动；CPU/DRM 已出实时帧） | `team-hisilicon-charlotte`<br>（`@echx9`） | BSP：[`hisilicon-charlotte-bsp`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-bsp)（公开）<br>Kernel：[`hisilicon-charlotte-kernel`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-kernel)（公开）<br>Overlay：[`huawei-qingyun-l420x-overlay`](https://github.com/PaeoniaOS-Devices/huawei-qingyun-l420x-overlay)（私有孵化）<br>Firmware：[`huawei-qingyun-l420x-firmware`](https://github.com/PaeoniaOS-Devices/huawei-qingyun-l420x-firmware)（永久私有） |
| 4 | **海思麒麟 `Kirin T90`**（`charlotte`） | **华为 MatePad Air 2024 柔光版**（`bky-w20n`） | `tablet` | **Stage 3**（硬件适配中：144Hz 桌面、`SPI3` 触控/主动笔、`hi1105` Wi-Fi/BT、H1-B2 TEE 桥接与原生 V2.5 `Enforcing`；相机阶段 2 与 `6.18` `sdd87` 待解；登记档案：[`devices/huawei/bky-w20n/`](devices/huawei/bky-w20n/)） | `team-hisilicon-charlotte`<br>（`@ljlVink`、`@Hi-Jiajun`） | BSP：[`hisilicon-charlotte-bsp`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-bsp)（公开）<br>Kernel：[`hisilicon-charlotte-kernel`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-kernel)（公开）<br>Overlay：[`huawei-bky-w20n-overlay`](https://github.com/PaeoniaOS-Devices/huawei-bky-w20n-overlay)（私有孵化）<br>Firmware：[`huawei-bky-w20n-firmware`](https://github.com/PaeoniaOS-Devices/huawei-bky-w20n-firmware)（永久私有） |
| 5 | **高通骁龙 `SM8850`**（第五代骁龙 8 至尊版） | **一加平板 3 Pro**（`opd2513`） | `tablet` | **私有孵化**（适配推进中） | `team-qualcomm-sm8850`<br>（`@ljlVink`） | BSP：[`qualcomm-sm8850-bsp`](https://github.com/PaeoniaOS-Devices/qualcomm-sm8850-bsp)（私有孵化）<br>Kernel：[`qualcomm-sm8850-kernel`](https://github.com/PaeoniaOS-Devices/qualcomm-sm8850-kernel)（私有孵化）<br>Overlay：[`oneplus-opd2513-overlay`](https://github.com/PaeoniaOS-Devices/oneplus-opd2513-overlay)（私有孵化）<br>Firmware：[`oneplus-opd2513-firmware`](https://github.com/PaeoniaOS-Devices/oneplus-opd2513-firmware)（永久私有） |
| 6 | **高通骁龙 `SM8850`**（第五代骁龙 8 至尊版） | **荣耀 WIN**（`aap-an00`） | `phone` | **私有孵化**（适配推进中） | `team-qualcomm-sm8850`<br>（`@Moss37`） | BSP：[`qualcomm-sm8850-bsp`](https://github.com/PaeoniaOS-Devices/qualcomm-sm8850-bsp)（私有孵化）<br>Kernel：[`qualcomm-sm8850-kernel`](https://github.com/PaeoniaOS-Devices/qualcomm-sm8850-kernel)（私有孵化）<br>Overlay：[`honor-aap-an00-overlay`](https://github.com/PaeoniaOS-Devices/honor-aap-an00-overlay)（私有孵化）<br>Firmware：[`honor-aap-an00-firmware`](https://github.com/PaeoniaOS-Devices/honor-aap-an00-firmware)（永久私有） |
| 7 | **高通骁龙 `SM8550`**（骁龙 8 Gen 2） | **小米平板 6S Pro 12.4**（`sheng`） | `tablet` | **私有孵化**（适配推进中） | `team-qualcomm-sm8550`<br>（`@Mark8924`） | BSP：[`qualcomm-sm8550-bsp`](https://github.com/PaeoniaOS-Devices/qualcomm-sm8550-bsp)（私有孵化）<br>Kernel：[`qualcomm-sm8550-kernel`](https://github.com/PaeoniaOS-Devices/qualcomm-sm8550-kernel)（私有孵化）<br>Overlay：[`xiaomi-sheng-overlay`](https://github.com/PaeoniaOS-Devices/xiaomi-sheng-overlay)（私有孵化）<br>Firmware：[`xiaomi-sheng-firmware`](https://github.com/PaeoniaOS-Devices/xiaomi-sheng-firmware)（永久私有） |
| 8 | **高通骁龙 `SM8250`**（骁龙 865） | **华为 MatePad 11**（`dby-w09`） | `tablet` | **私有孵化**（适配推进中） | `team-qualcomm-sm8250`<br>（`@UBC2008`） | BSP：[`qualcomm-sm8250-bsp`](https://github.com/PaeoniaOS-Devices/qualcomm-sm8250-bsp)（私有孵化）<br>Kernel：[`qualcomm-sm8250-kernel`](https://github.com/PaeoniaOS-Devices/qualcomm-sm8250-kernel)（私有孵化）<br>Overlay：[`huawei-dby-w09-overlay`](https://github.com/PaeoniaOS-Devices/huawei-dby-w09-overlay)（私有孵化）<br>Firmware：[`huawei-dby-w09-firmware`](https://github.com/PaeoniaOS-Devices/huawei-dby-w09-firmware)（永久私有） |
| 9 | **高通骁龙 `SM8250-AC`**（骁龙 870） | **小米平板 5 Pro**（`elish`） | `tablet` | **私有孵化**（适配推进中） | `team-qualcomm-sm8250`<br>（`@Lw5959`） | BSP：[`qualcomm-sm8250-bsp`](https://github.com/PaeoniaOS-Devices/qualcomm-sm8250-bsp)（私有孵化）<br>Kernel：[`qualcomm-sm8250-kernel`](https://github.com/PaeoniaOS-Devices/qualcomm-sm8250-kernel)（私有孵化）<br>Overlay：[`xiaomi-elish-overlay`](https://github.com/PaeoniaOS-Devices/xiaomi-elish-overlay)（私有孵化）<br>Firmware：[`xiaomi-elish-firmware`](https://github.com/PaeoniaOS-Devices/xiaomi-elish-firmware)（永久私有） |
| 10 | **联发科天玑 `MT6855`**（天玑 7020） | **摩托罗拉 Moto G54 5G**（`cancunf`） | `phone` | **私有孵化**（适配推进中） | `team-mediatek-mt6855`<br>（`@Cookie222333`） | BSP：[`mediatek-mt6855-bsp`](https://github.com/PaeoniaOS-Devices/mediatek-mt6855-bsp)（私有孵化）<br>Kernel：[`mediatek-mt6855-kernel`](https://github.com/PaeoniaOS-Devices/mediatek-mt6855-kernel)（私有孵化）<br>Overlay：[`motorola-cancunf-overlay`](https://github.com/PaeoniaOS-Devices/motorola-cancunf-overlay)（私有孵化）<br>Firmware：[`motorola-cancunf-firmware`](https://github.com/PaeoniaOS-Devices/motorola-cancunf-firmware)（永久私有） |
| 11 | **Apple `A9`**（`S8000 / S8003`） | **Apple iPhone 6s / 6s Plus**（`snowcastle`） | `phone` | **私有孵化**（已实机进入 OHOS 7.0 桌面与实验性 PowerVR 硬件加速） | `team-apple-a9`<br>（`@NanoTurtle1145`） | BSP：[`apple-a9-bsp`](https://github.com/PaeoniaOS-Devices/apple-a9-bsp)（私有孵化）<br>Kernel：[`apple-a9-kernel`](https://github.com/PaeoniaOS-Devices/apple-a9-kernel)（私有孵化）<br>Overlay：[`apple-snowcastle-overlay`](https://github.com/PaeoniaOS-Devices/apple-snowcastle-overlay)（私有孵化）<br>Firmware：[`apple-snowcastle-firmware`](https://github.com/PaeoniaOS-Devices/apple-snowcastle-firmware)（永久私有） |
| 12 | **高通骁龙 `SDM660`**（骁龙 660） | **OPPO R11s**（`r11s`） | `phone` | **私有孵化**（主线 Linux 7.2 + `edk2-msm` UEFI 底座就绪，适配推进中） | `team-qualcomm-sdm660`<br>（`@NanoTurtle1145`） | BSP：[`qualcomm-sdm660-bsp`](https://github.com/PaeoniaOS-Devices/qualcomm-sdm660-bsp)（私有孵化）<br>Kernel：[`qualcomm-sdm660-kernel`](https://github.com/PaeoniaOS-Devices/qualcomm-sdm660-kernel)（私有孵化）<br>Overlay：[`oppo-r11s-overlay`](https://github.com/PaeoniaOS-Devices/oppo-r11s-overlay)（私有孵化）<br>Firmware：[`oppo-r11s-firmware`](https://github.com/PaeoniaOS-Devices/oppo-r11s-firmware)（永久私有） |
| 13 | **小米玄戒 `XRING O1`** | **小米平板 7S Pro 12.5**（`violin`） | `tablet` | **私有孵化**（适配推进中） | `team-xiaomi-xring-o1`<br>（`@ChaYeWuu`） | BSP：[`xiaomi-xring-o1-bsp`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp)（公开）<br>Kernel：[`xiaomi-xring-o1-kernel`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-kernel)（公开）<br>Overlay：[`xiaomi-violin-overlay`](https://github.com/PaeoniaOS-Devices/xiaomi-violin-overlay)（私有孵化）<br>Firmware：[`xiaomi-violin-firmware`](https://github.com/PaeoniaOS-Devices/xiaomi-violin-firmware)（永久私有） |
| 14 | **联发科 `MT5895`**（Mali-G52 Bifrost v7） | **小米电视大师 77 英寸 OLED**（`tschick` / `L77M7-Z1`） | `tv` | **Stage 0**（私有孵化起步；Linux 6.18 LTS + 主线 `drm/panfrost` + Mesa PanVK / ANGLE-on-PanVK） | `team-mediatek-mt5895`<br>（`@Hi-Jiajun`） | BSP：[`mediatek-mt5895-bsp`](https://github.com/PaeoniaOS-Devices/mediatek-mt5895-bsp)（私有孵化）<br>Kernel：[`mediatek-mt5895-kernel`](https://github.com/PaeoniaOS-Devices/mediatek-mt5895-kernel)（私有孵化）<br>Overlay：[`xiaomi-tschick-overlay`](https://github.com/PaeoniaOS-Devices/xiaomi-tschick-overlay)（私有孵化）<br>Firmware：[`xiaomi-tschick-firmware`](https://github.com/PaeoniaOS-Devices/xiaomi-tschick-firmware)（永久私有） |

> **私有仓库访问说明**：私有孵化仓与永久固件仓仅对 `PaeoniaOS-Devices` 组织成员开放（`@PaeoniaOS-Devices/team-all-porters` 享有全组织私仓只读 `triage` 互看权限）。各外部开发者完全自主决定何时将个人仓业务代码迁入组织并保留原始 Git 署名。

---

## 2. 待核实候选机型

以下机型已有早期调研记录或预留目录，待对应维护者进一步确认适配计划后补齐 2+2 仓库建制：

| 设备代号 | 机型名称 | 芯片平台 | 当前状态说明 |
| :--- | :--- | :--- | :--- |
| `fuxi` | **小米 13** | 高通 `SM8550`（骁龙 8 Gen 2） | `qualcomm-sm8550-{bsp,kernel}` 内已预留骨架目录，待确认活跃维护者与实机日志。 |
| `gaokun` | **华为 MateBook E Go** | 高通骁龙 8cx Gen 3（`SC8280XP`） | 已有活跃主线 Linux + Vulkan 探索（`@SZTMBABY`），待确认 HarmonyOS / OpenHarmony 移植意向后启动新芯片接入。 |

---

## 3. 三大跨芯片公共复用池与认领指引

为消除不同芯片团队间的重复造轮子，跨芯片公共能力沉淀于以下三大复用池（并与 [`PaeoniaOS/core`](https://github.com/PaeoniaOS/core) 及 [`PaeoniaOS/builder`](https://github.com/PaeoniaOS/builder) 协同）：

| 公共复用池仓库 | 可见性与许可 | 覆盖目录与复用内容 | 团队权限 |
| :--- | :--- | :--- | :--- |
| [`PaeoniaOS/ohos-kernel-drivers`](https://github.com/PaeoniaOS/ohos-kernel-drivers) | 公开（`GPL-2.0-only`） | 跨芯片 OHOS 通用内核驱动与配置片段：`accesstokenid/`、`ashmem/`、`ion-compat/`、`configs/{5.10,6.6,6.12,6.18}/`。 | `team-core-maintainers`（`maintain`）、`team-device-maintainers`（`triage`） |
| [`PaeoniaOS/mesa-ohos`](https://github.com/PaeoniaOS/mesa-ohos) | 公开（`MIT`） | 跨芯片 Mesa 3D OpenHarmony WSI 与开源 GPU 配方：`wsi-ohos/`、`turnip/`（含 Adreno `Turnip` / `Freedreno` `FD5xx`）、`panvk/`、`venus/`、`icd/`、`scripts/`，以及 Imagination `PowerVR`（`pvr` + Zink）协同方向。 | `team-core-maintainers`（`maintain`）、`team-device-maintainers`（`triage`） |
| [`PaeoniaOS-Devices/qualcomm-common`](https://github.com/PaeoniaOS-Devices/qualcomm-common) | 私有孵化（`Apache-2.0`） | 跨代高通通用用户态共享模块：`qrtr-glink/`、`audio-spf/`、`fastrpc/`、`wcn-connectivity/`。 | `team-qualcomm-sdm660`、`team-qualcomm-sm8250`、`team-qualcomm-sm8550`、`team-qualcomm-sm8850`（`maintain`）；`team-all-porters`（`triage`） |

### 跨芯片公共模块认领防撞车流程

1. 动工前在 `PaeoniaOS/.github` 提交极简 [跨芯片公共模块认领防撞卡（Shared Module Claim / RFC）](https://github.com/PaeoniaOS/.github/issues/new?template=shared_module_rfc.yml)，写明模块名、拟复用芯片范围、开源许可与目标公共仓。
2. 与目标仓维护团队对齐接口边界，避免同质能力在多个芯片仓反复重写。
3. 提交干净纯源码 PR 并附带 DCO 1.1 签署（`git commit -s`），完整保留原作者提交归属。
