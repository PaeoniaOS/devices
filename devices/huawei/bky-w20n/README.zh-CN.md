[English](README.md) | **简体中文**

# 华为 MatePad Air 2024 柔光版（`bky-w20n`）：Stage 3（硬件适配中）

**华为 MatePad Air 2024 柔光版（`bky-w20n`，海思 `Kirin T90` / `hisilicon-charlotte`）** 的机型声明档案与能力索引。

> **把鸿蒙带到更多设备。** PaeoniaOS 是将 HarmonyOS 与 OpenHarmony 移植到非原生硬件的开源社区，并非独立操作系统。

## 对应仓库（`PaeoniaOS-Devices`）

- **用户态硬件适配仓**：[`PaeoniaOS-Devices/hisilicon-charlotte-bsp`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-bsp)（`profiles/huawei/bky-w20n/`）
- **硬件与驱动状态总表**：[查看硬件与驱动状态](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-bsp/blob/main/profiles/huawei/bky-w20n/HARDWARE.zh-CN.md)
- **内核与设备树仓**：[`PaeoniaOS-Devices/hisilicon-charlotte-kernel`](https://github.com/PaeoniaOS-Devices/hisilicon-charlotte-kernel)（`main`）
- **板级覆盖仓（私有孵化）**：[`PaeoniaOS-Devices/huawei-bky-w20n-overlay`](https://github.com/PaeoniaOS-Devices/huawei-bky-w20n-overlay)
- **闭源固件隔离仓（永久私有）**：[`PaeoniaOS-Devices/huawei-bky-w20n-firmware`](https://github.com/PaeoniaOS-Devices/huawei-bky-w20n-firmware)

## 本目录文件说明

- [`device.yaml`](device.yaml)：声明式机型配置清单，由 `scripts/validate_registry.py` 校验。
- [`capabilities.json`](capabilities.json)：硬件功能开关声明，供系统控制中心读取。
- [`tier0-preload.txt`](tier0-preload.txt)：EROFS 打包建议保持免压的热高频共享库清单。

## 安全红线

- 可写刷机白名单仅限 `boot`、`ramdisk`、`super`；卖家 9 大禁动分区（`sdd3..sdd11`：`modem_secure`、`nvme`、`conn_calidata`、`certification`、`oeminfo`、`secure_storage`、`modemnvm_factory`、`modemnvm_backup`、`modemnvm_img`）严禁触碰。
- 零远程闭源固件（`byof_inputs.zero_remote_blobs: true`）。

## 本地校验

```bash
python3 scripts/validate_registry.py
python3 scripts/check_hygiene.py
```
