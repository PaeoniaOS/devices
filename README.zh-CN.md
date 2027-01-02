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
  <a href="https://paeoniaos.com/zh/porting/manifest-schema">清单规范</a> |
  <a href="https://github.com/PaeoniaOS/PaeoniaOS">旗舰主仓</a>
</p>

> [!NOTE]
> PaeoniaOS **并非独立操作系统**。本仓库仅收录纯文本机型清单与能力开关（零闭源固件）。详见 [`PaeoniaOS/.github/LEGAL.zh-CN.md`][legal]。

## 已登记设备

| 机型（代号） | 芯片平台 | 阶段 | 清单与芯片仓 |
| :--- | :--- | :--- | :--- |
| 小米 15S Pro（`dijun`） | `xiaomi-xring-o1` | `Stage 3` | [`dijun/`][m-dijun]、[xring-o1][x-bsp] |

> [!TIP]
> 完整芯片平台与机型花名册以 [`catalog/devices.json`](catalog/devices.json) 为唯一权威数据源，并确定性派生 [`PORTING-MATRIX.zh-CN.md`](PORTING-MATRIX.zh-CN.md)（[English](PORTING-MATRIX.md)）。

## 目录结构

每台已登记机型位于 `devices/<厂商>/<代号>/`：

| 文件 | 用途 |
| :--- | :--- |
| `device.yaml` | 对照 `device.schema.json` 校验的声明式机型清单 |
| `capabilities.json` | 供 `control-center` 读取的硬件能力开关表 |
| `tier0-preload.txt` | 16 核 EROFS 打包下保持免压的 `>= 64 KiB` 热库清单 |
| `README.md` / `README.zh-CN.md` | 双语简介、硬件矩阵链接与本地自检命令 |

## 本地校验

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -O -B scripts/validate_registry.py --check-matrix
PYTHONDONTWRITEBYTECODE=1 python3 -O -B -m unittest discover -s tests -v
PYTHONDONTWRITEBYTECODE=1 python3 -O -B ../.github/scripts/hygiene_gate.py --root . --profile default
```

> **CI 校验边界**：公开 CI 运行组织统一卫生/DCO 1.1 门禁（`PaeoniaOS/.github`）、`scripts/validate_registry.py --check-matrix` 与 `tests/test_devices_ssot.py`；**不**执行外部 JSON-Schema 校验（由 `PaeoniaOS/builder` 负责）、私有仓访问或实机测试。

## 参考资料与致谢

- [OpenHarmony][ohos]（`Apache-2.0`）、[Linux Kernel 文档][kdocs]（`GPL-2.0-only`）、[Android `liblp`][liblp]（`Apache-2.0`）、[`erofs-utils`][erofs]、[`edk2-msm`][edk2]、[小米开源内核][micode]、[华为开源中心][hw-oss]
- 完整 52 条上游参考资料目录：[paeoniaos.com/zh/community/references](https://paeoniaos.com/zh/community/references)

## 协议与贡献

- 遵循 [Apache-2.0](LICENSE)。提交须带 DCO 1.1 签署（`git commit -s`），详见 [`PaeoniaOS/.github/CONTRIBUTING.zh-CN.md`][contrib]。独立开源项目，与任何硬件厂商无隶属关系。

[legal]: https://github.com/PaeoniaOS/.github/blob/main/LEGAL.zh-CN.md
[contrib]: https://github.com/PaeoniaOS/.github/blob/main/CONTRIBUTING.zh-CN.md
[m-dijun]: devices/xiaomi/dijun/
[x-bsp]: https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp
[ohos]: https://www.openharmony.cn/
[kdocs]: https://docs.kernel.org/
[liblp]: https://source.android.com/docs/core/ota/dynamic_partitions/implement
[erofs]: https://git.kernel.org/pub/scm/linux/kernel/git/xiang/erofs-utils.git
[edk2]: https://github.com/edk2-porting/edk2-msm
[micode]: https://github.com/MiCode/Xiaomi_Kernel_OpenSource
[hw-oss]: https://consumer.huawei.com/en/opensource/
