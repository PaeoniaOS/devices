[English](README.md) | **简体中文**

<p align="center">
  <img src="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/paeonia-icon.svg" width="68" height="68" alt="PaeoniaOS 标志" />
</p>

<h1 align="center">PaeoniaOS/devices</h1>

<p align="center">
  面向 HarmonyOS 与 OpenHarmony 硬件移植的声明式机型档案索引与在研矩阵
</p>

<p align="center">
  <a href="https://github.com/PaeoniaOS/devices/actions/workflows/ci.yml"><img alt="CI 状态" src="https://github.com/PaeoniaOS/devices/actions/workflows/ci.yml/badge.svg" /></a>
  <a href="LICENSE"><img alt="许可证：Apache-2.0" src="https://img.shields.io/badge/%E8%AE%B8%E5%8F%AF%E8%AF%81-Apache--2.0-23644C" /></a>
  <a href="https://paeoniaos.com/zh/devices/"><img alt="文档站" src="https://img.shields.io/badge/%E6%96%87%E6%A1%A3-paeoniaos.com-D62846" /></a>
</p>

<p align="center">
  <a href="PORTING-MATRIX.zh-CN.md">在研矩阵</a> |
  <a href="https://paeoniaos.com/zh/devices/">设备总览</a> |
  <a href="https://paeoniaos.com/zh/devices/manifest-schema">清单规范</a> |
  <a href="https://github.com/PaeoniaOS/PaeoniaOS">旗舰主仓</a> |
  <a href="https://github.com/PaeoniaOS-Devices">PaeoniaOS-Devices</a>
</p>

> [!NOTE]
> PaeoniaOS **并非独立操作系统**或发行版，不开发新操作系统。本仓库仅收录纯文本机型清单与能力配置，不托管厂商闭源固件或商业镜像，详见 [`PaeoniaOS/.github/LEGAL.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.zh-CN.md)。

## `2+2` 芯片与机型分层架构

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/diagrams/porting-2plus2-zh-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/diagrams/porting-2plus2-zh-light.svg" />
    <img src="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/diagrams/porting-2plus2-zh-light.svg" alt="PaeoniaOS 2+2 移植架构与工作区同步流程" width="100%" />
  </picture>
</p>

## 已登记设备

| 机型 | 代号 | 形态 | 芯片平台 | 状态 | 仓库与档案 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 小米 15S Pro | `dijun` | `phone` | `xiaomi-xring-o1` | Stage 3 真机适配，已验证 Day-0 `SELinux Enforcing=1` | [`xiaomi-xring-o1-bsp`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp) / [`xiaomi-xring-o1-kernel`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-kernel) / [`devices/xiaomi/dijun/`](devices/xiaomi/dijun/) |
| 华为 MatePad Air 2024 柔光版 | `bky-w20n` | `tablet` | `hisilicon-charlotte` | Stage 3 硬件适配（双轨 `6.18.67-lts` / `5.10.43 #20` 与原生 `SLG .130` V2.5 `Enforcing`，相机阶段 2 待解） | [`hisilicon-charlotte-bsp`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-bsp) / [`hisilicon-charlotte-kernel`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-kernel) / [`devices/huawei/bky-w20n/`](devices/huawei/bky-w20n/) |

> [!TIP]
> 覆盖 10 个芯片平台、14 台确认在研机型与公共复用池的完整实况见 [`PORTING-MATRIX.zh-CN.md`](PORTING-MATRIX.zh-CN.md)（[English](PORTING-MATRIX.md)）。华为擎云 L420x（`hisilicon-charlotte`，Stage 1 基础启动，CPU/DRM 已出实时帧，原生 OHOS 桌面受阻于 `SA10`，GPU/HVGR 未启动）已在 [`hisilicon-charlotte-bsp`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-bsp) 与 [`hisilicon-charlotte-kernel`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-kernel) 公开源码，机型档案待补齐登记。

## 目录结构

每台已登记机型拥有独立目录 `devices/<厂商>/<代号>/`：

| 文件 | 用途 |
| :--- | :--- |
| `device.yaml` | 对照 `device.schema.json` 校验的声明式机型清单。 |
| `capabilities.json` | 供 `PaeoniaOS/core` 控制中心读取的硬件能力开关表。 |
| `tier0-preload.txt` | 16 核 EROFS 打包下保持免压的热高频共享库清单。 |
| `README.md` / `README.zh-CN.md` | 双语机型简介、硬件矩阵链接与本地自检命令。 |

<details>
<summary>同芯片多机型复用与清单字段说明</summary>

- `device.yaml` 按 [`PaeoniaOS/builder/schemas/device.schema.json`](https://github.com/PaeoniaOS/builder/blob/main/schemas/device.schema.json) 校验，包含 `soc.bsp_repo`、`soc.kernel_repo`、`soc.bsp_profile`、可选 `soc.device_overlay_repo`、`kernel.dtbo_target` 以及核心组件最低兼容版本。
- 同芯片平台的多款机型各自维护 `devices/<厂商>/<代号>/` 目录，通过不同的 `bsp_profile` / `device_overlay_repo` 和 `dtbo_target` 复用共享的 `PaeoniaOS-Devices/<厂商>-<芯片>-{bsp,kernel}`。
- `tier0-preload.txt` 列出在统一 16 核 EROFS 配置下需保留免压的热高频库（`>= 64 KiB` 热代码）。

</details>

## 本地校验

```bash
python3 scripts/validate_registry.py
python3 scripts/check_hygiene.py
```

## 参考资料与致谢

- 核心上游规范：[OpenHarmony 官网](https://www.openharmony.cn/)（`Apache-2.0`）、[Linux Kernel 官方文档](https://docs.kernel.org/)（`GPL-2.0-only`）与 [Android 动态分区与 `liblp`](https://source.android.com/docs/core/ota/dynamic_partitions/implement)（`Apache-2.0`）
- 分区与主线启动参考：[`erofs-utils`](https://git.kernel.org/pub/scm/linux/kernel/git/xiang/erofs-utils.git)、[`edk2-msm`（Renegade Project）](https://github.com/edk2-porting/edk2-msm)、[Xiaomi Kernel OpenSource（MiCode）](https://github.com/MiCode/Xiaomi_Kernel_OpenSource) 与 [Huawei Open Source Release Center](https://consumer.huawei.com/en/opensource/)
- 完整 52 条上游参考资料目录：[paeoniaos.com/zh/community/references](https://paeoniaos.com/zh/community/references)

## 相关链接与协议

- 入口主仓与文档：[`PaeoniaOS/PaeoniaOS`](https://github.com/PaeoniaOS/PaeoniaOS) | [`paeoniaos.com/zh/devices/`](https://paeoniaos.com/zh/devices/) | [`PaeoniaOS/builder`](https://github.com/PaeoniaOS/builder) | [`DEVICE-GUIDELINES.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/DEVICE-GUIDELINES.zh-CN.md)
- 协议与贡献：[Apache-2.0](LICENSE)。提交须附带 DCO 1.1 签名（`git commit -s`），详见 [`CONTRIBUTING.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/CONTRIBUTING.zh-CN.md)。独立开源项目，与任何硬件厂商无隶属关系。
