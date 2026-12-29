[English](README.md) | **简体中文**

# PaeoniaOS/devices

[![CI 状态](https://github.com/PaeoniaOS/devices/actions/workflows/ci.yml/badge.svg)](https://github.com/PaeoniaOS/devices/actions/workflows/ci.yml) [![许可证：Apache-2.0](https://img.shields.io/badge/%E8%AE%B8%E5%8F%AF%E8%AF%81-Apache--2.0-23644C)](LICENSE) [![文档站](https://img.shields.io/badge/%E6%96%87%E6%A1%A3-paeoniaos.com-D62846)](https://paeoniaos.com/zh/devices/)

面向 HarmonyOS 与 OpenHarmony 移植的声明式机型档案索引（`devices/<厂商>/<代号>/`）与全员在研矩阵。PaeoniaOS 不是独立操作系统或发行版，不托管厂商闭源固件或商业镜像，详见 [`LEGAL.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/LEGAL.zh-CN.md)。

## 已登记设备

| 机型 | 代号 | 形态 | 芯片 | 状态 | 仓库与档案 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 小米 15S Pro | `dijun` | `phone` | `xiaomi-xring-o1` | Stage 3：真机硬件适配；Day-0 `SELinux Enforcing=1`（`neverallow == 0`） | [`xiaomi-xring-o1-bsp`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp) / [`xiaomi-xring-o1-kernel`](https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-kernel) / [`devices/xiaomi/dijun/`](devices/xiaomi/dijun/) |

完整在研矩阵（9 芯片系、13 台确认在研机型与三大公共复用池）见 [`PORTING-MATRIX.zh-CN.md`](PORTING-MATRIX.zh-CN.md)（[English](PORTING-MATRIX.md)）。`华为擎云 L420x`（`hisilicon-charlotte`，Stage 1 基础启动，CPU/DRM 已出实时帧，原生 OHOS 桌面卡在 `SA10`，GPU/HVGR 未启动）已在 [`hisilicon-charlotte-bsp`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-bsp) 与 [`hisilicon-charlotte-kernel`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-kernel) 公开源码，机型档案待登记。

## 目录规范

每台已登记设备对应独立目录 `devices/<厂商>/<代号>/`：
- `device.yaml`：按 [`PaeoniaOS/builder/schemas/device.schema.json`](https://github.com/PaeoniaOS/builder/blob/main/schemas/device.schema.json) 校验的声明式清单（含 `soc.bsp_repo`、`soc.kernel_repo`、`soc.bsp_profile`、可选 `soc.device_overlay_repo`、`kernel.dtbo_target` 与最低兼容版本）。
- `capabilities.json`：供 `PaeoniaOS/core/device-parts/control-center` 读取的硬件能力开关表。
- `tier0-preload.txt`：16 核 EROFS 配置下保留免压的热高频库（`>= 64 KiB`）。
- `README.md` 与 `README.zh-CN.md`：双语机型摘要、硬件矩阵链接与本地校验命令。

同芯片多机型各自建 `devices/<厂商>/<代号>/` 目录，通过不同的 `bsp_profile` / `device_overlay_repo` 与 `dtbo_target` 复用共享的 `PaeoniaOS-Devices/<厂商>-<芯片>-{bsp,kernel}`。

## 本地校验

```bash
python3 scripts/validate_registry.py
python3 scripts/check_hygiene.py
```

## 相关链接与协议

- 入口总仓与文档：[`PaeoniaOS/PaeoniaOS`](https://github.com/PaeoniaOS/PaeoniaOS) | [`paeoniaos.com/zh/devices/`](https://paeoniaos.com/zh/devices/) | [`PaeoniaOS/builder`](https://github.com/PaeoniaOS/builder) | [`DEVICE-GUIDELINES.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/DEVICE-GUIDELINES.zh-CN.md)
- 协议与贡献：[Apache-2.0](LICENSE)。提交须带 DCO 1.1 签名（`git commit -s`），详见 [`CONTRIBUTING.zh-CN.md`](https://github.com/PaeoniaOS/.github/blob/main/CONTRIBUTING.zh-CN.md)。独立开源项目，与任何硬件厂商无隶属关系。
