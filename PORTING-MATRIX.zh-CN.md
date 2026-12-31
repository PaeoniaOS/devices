[English](PORTING-MATRIX.md) | **简体中文**

# PaeoniaOS 全员在研设备花名册（11 大芯片组 / 15 台确认机型）

PaeoniaOS 将 HarmonyOS 与 OpenHarmony 移植到非原生硬件（并非独立操作系统）。每台设备均采用 `2+2` 仓库分层（`<芯片厂商>-<芯片>-{bsp,kernel}` + `<品牌>-<代号>-{overlay,firmware}`）。私有孵化仓与永久私有固件仓一律仅以行内代码标注（零外网 404 链接）。详见 [`TEAM-GOVERNANCE.zh-CN.md`][gov] 与 [`LEGAL.zh-CN.md`][legal]。

## 1. 主力实机维护（2 台）

| 机型（代号） | 芯片平台 | 阶段 | 公开仓库 |
| :--- | :--- | :--- | :--- |
| 小米 15S Pro（`dijun`） | `XRING O1` | `Stage 3` | [xring-bsp][x-bsp]、[xring-kern][x-kern]、[清单][m-dijun] |
| 华为擎云 L420x（`qingyun-l420x`） | `Kirin 9000C` | `Stage 1` | [charlotte-bsp][h-bsp]、[charlotte-kern][h-kern] |

## 2. 社区与孵化设备（13 台）

| 机型（代号） | 芯片平台 | 阶段 | 维护者 |
| :--- | :--- | :--- | :--- |
| 小米平板 7 Ultra（`jinghu`） | `XRING O1` | `私有孵化` | `@wfqefwqf`、`@ayyy7128`、`@Lw5959` |
| 小米平板 7S Pro（`violin`） | `XRING O1` | `私有孵化` | `@ChaYeWuu` |
| iPhone 6s / 6s Plus（`snowcastle`） | `Apple A9` | `Stage 1-2` | `@NanoTurtle1145` |
| OPPO R11s（`r11s`） | `SDM660` | `私有孵化` | `@NanoTurtle1145` |
| 一加平板 3 Pro（`opd2513`） | `SM8850` | `私有孵化` | `@ljlVink` |
| 荣耀 WIN（`aap-an00`） | `SM8850` | `私有孵化` | `@Moss37` |
| 小米 15（`dada`） | `SM8750` | `私有孵化` | `@Tiu000` |
| 小米平板 6S Pro（`sheng`） | `SM8550` | `私有孵化` | `@Mark8924` |
| 华为 MatePad 11（`dby-w09`） | `SM8250` | `私有孵化` | `@UBC2008` |
| 小米平板 5 Pro（`elish`） | `SM8250-AC` | `私有孵化` | `@Lw5959` |
| 红米 Note 10 Pro 5G（`chopin`） | `MT6891` | `私有孵化` | `@Dream-s-Wang` |
| Moto G54 5G（`cancunf`） | `MT6855` | `私有孵化` | `@Cookie222333` |
| 小米电视大师 77（`tschick`） | `MT5895` | `Stage 0` | `@Hi-Jiajun` |

## 3. 各机型实况与 `2+2` 仓库明细（Notes）

- **`xiaomi/dijun`**（`phone`，`@Hi-Jiajun`）：Stage 3 硬件适配，Linux `6.18.67-4k` LTS 真机验证 Day-0 `SELinux Enforcing=1`（`neverallow == 0`）；私有 `xiaomi-dijun-overlay`，永久私有 `xiaomi-dijun-firmware`。
- **`huawei/qingyun-l420x`**（`laptop`，`@echx9`）：Stage 1 原厂未改 UOS `5.10.97` 内核已输出 CPU/DRM 实时帧并通网口 SSH，原生 OHOS 桌面受阻于 `SA10`，GPU/HVGR 未开始；私有 `huawei-qingyun-l420x-overlay`，永久私有 `huawei-qingyun-l420x-firmware`。
- **`xiaomi/jinghu`**（`tablet`）：Slot-A 真机已验离电开机、`3200x2136@120Hz` SceneBoard 桌面、`120Hz` THP 触控、`hdcd` 与持久化 `o80_data_a`，Wi-Fi/音频/Enforcing 待适配；共享公开 `xiaomi-xring-o1-{bsp,kernel}` 与私有 `xiaomi-jinghu-{overlay,firmware}`。
- **`xiaomi/violin`**（`tablet`）：共享公开 `xiaomi-xring-o1-{bsp,kernel}` 与私有 `xiaomi-violin-{overlay,firmware}`。
- **`apple/snowcastle`**（`phone`，Apple A9 `S8000`/`S8003`）：16K 页主线 Linux 已实机进入 OHOS 7.0 桌面并推进实验性 PowerVR 加速；私有 `apple-a9-{bsp,kernel}` 与 `apple-snowcastle-{overlay,firmware}`。
- **`oppo/r11s`**（`phone`，SDM660）：主线 Linux 与 `edk2-msm` UEFI 就绪，正推进 Freedreno `FD5xx`；私有 `qualcomm-sdm660-{bsp,kernel}` 与 `oppo-r11s-{overlay,firmware}`。
- **高通私有孵化机型**（`oneplus/opd2513`、`honor/aap-an00`、`xiaomi/dada`、`xiaomi/sheng`、`huawei/dby-w09`、`xiaomi/elish`）：私有 `qualcomm-{sm8850,sm8750,sm8550,sm8250}-{bsp,kernel}` 与 `<brand>-<codename>-{overlay,firmware}`，共享私有 `PaeoniaOS-Devices/qualcomm-common`。
- **`xiaomi/chopin`**（`phone`，红米 Note 10 Pro 5G 国行版，MT6891 天玑 1100）：私有 `mediatek-mt6891-{bsp,kernel}` 与 `xiaomi-chopin-{overlay,firmware}`。
- **`motorola/cancunf`**（`phone`，MT6855 天玑 7020）：私有 `mediatek-mt6855-{bsp,kernel}` 与 `motorola-cancunf-{overlay,firmware}`。
- **`xiaomi/tschick`**（`tv`，小米电视大师 77 英寸 OLED / `L77M7-Z1`，MT5895 Mali-G52 Bifrost v7）：TV 形态 Stage 0 孵化，面向 Linux 6.18 LTS + 主线 `drm/panfrost` + Mesa PanVK / ANGLE-on-PanVK；私有 `mediatek-mt5895-{bsp,kernel}` 与 `xiaomi-tschick-{overlay,firmware}`。
- **组织内互看权限**：`PaeoniaOS-Devices` 移植成员对全部私有孵化仓享有只读 `triage` 权限；外部开发者完全自主决定代码迁入节奏并保留原始 Git 署名。

## 4. 待核实候选机型

| 代号 | 机型名称 | 芯片平台 | 当前状态 |
| :--- | :--- | :--- | :--- |
| `fuxi` | 小米 13 | `SM8550` | 已预留骨架目录，待确认活跃维护者 |
| `gaokun` | 华为 MateBook E Go | `SC8280XP` | 主线 Linux + Vulkan 探索（`@SZTMBABY`），待准入 |

## 5. 三大跨芯片公共复用池

| 公共复用池 | 可见性与许可 | 覆盖范围 |
| :--- | :--- | :--- |
| [`ohos-kernel-drivers`][kdrv] | 公开（`GPL-2.0-only`，`RFC 骨架`） | 规划 OHOS 通用内核驱动与 Kconfig（源码待合入） |
| [`mesa-ohos`][mesa] | 公开（`MIT`，`RFC 骨架`） | 规划 Mesa WSI 与开源 GPU 配方（源码待合入） |
| `qualcomm-common` | 私有（`Apache-2.0`） | 高通共享 `qrtr-glink`、`audio-spf`、`fastrpc`、`wcn` |

### 跨芯片公共模块认领流程

1. 动工前提交 [跨芯片公共模块认领防撞卡（RFC）][rfc]，避免重复实现。
2. 与目标池维护者对齐接口后，提交附带 DCO 1.1 签署（`git commit -s`）的纯源码 PR。

[gov]: https://github.com/PaeoniaOS-Devices/.github/blob/main/TEAM-GOVERNANCE.zh-CN.md
[legal]: https://github.com/PaeoniaOS/.github/blob/main/LEGAL.zh-CN.md
[x-bsp]: https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp
[x-kern]: https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-kernel
[h-bsp]: https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-bsp
[h-kern]: https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-kernel
[m-dijun]: devices/xiaomi/dijun/
[kdrv]: https://github.com/PaeoniaOS/ohos-kernel-drivers
[mesa]: https://github.com/PaeoniaOS/mesa-ohos
[rfc]: https://github.com/PaeoniaOS/.github/issues/new?template=shared_module_rfc.yml
