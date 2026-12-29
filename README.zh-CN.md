[English](README.md) | **简体中文**

# PaeoniaOS/devices

[![CI 状态](https://github.com/PaeoniaOS/devices/actions/workflows/ci.yml/badge.svg)](https://github.com/PaeoniaOS/devices/actions/workflows/ci.yml) [![最新版本](https://img.shields.io/github/v/release/PaeoniaOS/devices?include_prereleases&label=%E7%89%88%E6%9C%AC)](https://github.com/PaeoniaOS/devices/releases) [![开源许可证：Apache-2.0](https://img.shields.io/badge/%E8%AE%B8%E5%8F%AF%E8%AF%81-Apache--2.0-23644C)](LICENSE) [![官方文档站](https://img.shields.io/badge/%E6%96%87%E6%A1%A3-PaeoniaOS_%E4%B8%AD%E6%96%87%E9%97%A8%E6%88%B7-D62846)](https://paeoniaos.com/zh/devices/)

**面向 HarmonyOS / OpenHarmony 移植的适配设备索引与声明式机型档案仓（按 `devices/<厂商>/<代号>/` 二级目录管理）**

> **官方文档专题**：[支持设备总览：PaeoniaOS 文档站](https://paeoniaos.com/zh/devices/) | **[全员在研设备花名册（9 大芯片组 / 13 台机型与三大公共池）](PORTING-MATRIX.zh-CN.md)**  
> **项目定位与合规说明**：**把鸿蒙带到更多设备。** PaeoniaOS **并非独立操作系统**，而是将 HarmonyOS 与 OpenHarmony 移植到非原生硬件的开源项目（提供硬件适配层、内核校验、图形恢复与测试工具）。当前处于早期迭代阶段，公开仓库不托管闭源固件或商业预编译镜像；完整合规与非官方关联说明见 [`LEGAL.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.zh-CN.md)。

---

## 1. 已登记设备

| 生产厂商 | 设备代号 | 机型名称 | 形态 | 芯片平台 | 工程状态 | 硬件驱动状态 | 相关仓库 | 机型档案 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **小米** | `dijun` | **Xiaomi 15S Pro** | `phone` | `xiaomi-xring-o1` | **Stage 3（硬件适配中；已实机验证 Day-0 `SELinux Enforcing=1`）** | [按设备树查看](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp/blob/main/profiles/xiaomi/dijun/HARDWARE.zh-CN.md)<br>[官网机型专题](https://paeoniaos.com/zh/devices/xiaomi-dijun) | [`xiaomi-xring-o1-bsp`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp)<br>[`xiaomi-xring-o1-kernel`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-kernel) | [`devices/xiaomi/dijun/`](devices/xiaomi/dijun/) |

> **实机安全验证口径**：`dijun`（`Xiaomi 15S Pro`，玄戒 `XRING O1`）已完成真机 **Day-0 `SELinux Enforcing=1`** 启动与策略校验（`neverallow == 0`，关键开机服务零可触发 AVC 拒绝）。详见 [Xiaomi 15S Pro 专题文档](https://paeoniaos.com/zh/devices/xiaomi-dijun)。

### 全员在研设备花名册与适配推进中

- **完整全员在研花名册（9 大芯片组 / 13 台确认在研机型 + 2 台待核实 + 3 大跨芯片公共池）**：详见 **[`PORTING-MATRIX.zh-CN.md`](PORTING-MATRIX.zh-CN.md)**（英文版：[`PORTING-MATRIX.md`](PORTING-MATRIX.md)），汇总全部 2+2 四件套仓库链接、当前 Stage、负责团队与公共复用池认领指引。
- **华为擎云 L420x**（`laptop`，`hisilicon-charlotte`，**Stage 1 基础可启动**）：Stage 1 源码已发布于 [`hisilicon-charlotte-bsp`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-bsp) 与 [`hisilicon-charlotte-kernel`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-kernel)（原厂 UOS `5.10.97-arm64-desktop-full` 未改内核 + 空补丁序列 + 可选 `ion_compat.c`；`drm-query`/DRM splash/CPU 软件桌面已出实时帧；网口 SSH/SCP 为主、数据盘复用 `/dev/sdd7`；原生 OpenHarmony 桌面阻塞于 `SA10` 可见性；`GPU/HVGR` 未开始；GPL-3.0 衍生 HDI VDI 已按许可隔离排除）。待清单就绪后通过 PR 登记 `devices/huawei/qingyun-l420x/`。

---

## 2. 二级目录与机型档案规范

每台已登记设备都在 **`devices/<厂商>/<代号>/`** 下拥有独立目录，包含 5 份纯文本文件：
- `device.yaml`：声明式机型总表（依据 [`PaeoniaOS/builder/schemas/device.schema.json`](https://github.com/PaeoniaOS/builder/blob/main/schemas/device.schema.json) 校验），指向对应 `bsp_repo`、`kernel_repo`、`bsp_profile`（或可选外部 `device_overlay_repo`）、`dtbo_target` 以及所兼容的 `PaeoniaOS/core` 与 `PaeoniaOS/builder` 最低版本号。
- `capabilities.json`：硬件能力开关表，供系统控制中心动态读取。
- `tier0-preload.txt`：统一 16 核单档 EROFS 中建议保留免压的热高频库清单（`>= 64 KiB` 热代码免压）。
- `README.md` 与 `README.zh-CN.md`：中英双语机型说明、硬件驱动总表入口与本地配方校验命令。

### 同芯片多机型如何登记

使用同款芯片的不同设备在本仓库中**各自拥有独立的二级目录**（如 `devices/<厂商>/<代号>/`），同时指向共享的 `PaeoniaOS-Devices/<厂商>-<芯片>-bsp`（通过 `bsp_profile` 或独立覆盖仓 `device_overlay_repo` 区分板级配置）与 `PaeoniaOS-Devices/<厂商>-<芯片>-kernel`（通过不同的 `dtbo_target` 区分设备树），无需分叉仓库或复制代码。

---

## 3. 快速上手（本地自动化校验）

```bash
python3 scripts/validate_registry.py
```

---

## 4. 相关仓库

- **官方文档站点**：[支持设备总览](https://paeoniaos.com/zh/devices/) 与 [Xiaomi 15S Pro（`dijun`）专题](https://paeoniaos.com/zh/devices/xiaomi-dijun)
- **Schema 校验器与准入规范**：[`PaeoniaOS/builder`](https://github.com/PaeoniaOS/builder) 与 [`DEVICE-GUIDELINES.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/DEVICE-GUIDELINES.zh-CN.md)
- **芯片适配仓库**：[`PaeoniaOS-Devices/.github`](https://github.com/PaeoniaOS-Devices/.github)、[`PaeoniaOS-Devices/xiaomi-xring-o1-bsp`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp) 与 [`PaeoniaOS-Devices/xiaomi-xring-o1-kernel`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-kernel)

---

## 5. 开源许可证与合规

- 采用 [Apache License, Version 2.0](LICENSE) 开源发布。
- **开源合规与贡献**：仅接收纯文本源码与配置（不含任何闭源固件或编译二进制），提交须附带 DCO 1.1 签名（`git commit -s`），提交 PR 前可运行 `python3 scripts/check_hygiene.py` 自检，详见 [`LEGAL.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.zh-CN.md) 与 [`CONTRIBUTING.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/CONTRIBUTING.zh-CN.md)。
- **项目定位与非官方声明**：PaeoniaOS 并非独立操作系统，而是将 HarmonyOS 与 OpenHarmony 移植到非原生硬件的独立开源项目，与各芯片及终端厂商无隶属或背书关系，文中品牌名称仅用于硬件兼容说明。
