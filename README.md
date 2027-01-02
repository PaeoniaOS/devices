**English** | [简体中文](README.zh-CN.md)

<p align="center">
  <img src="https://raw.githubusercontent.com/PaeoniaOS/.github/main/brand/paeonia-icon.svg" width="68" height="68" alt="PaeoniaOS Emblem" />
</p>

<h1 align="center">PaeoniaOS/devices</h1>

<p align="center">
  Declarative device manifests and the active porting registry for HarmonyOS &amp; OpenHarmony hardware bring-up
</p>

<p align="center">
  <a href="https://github.com/PaeoniaOS/devices/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/PaeoniaOS/devices/actions/workflows/ci.yml/badge.svg" /></a>
  <a href="LICENSE"><img alt="License: Apache-2.0" src="https://img.shields.io/badge/License-Apache--2.0-23644C" /></a>
  <a href="https://paeoniaos.com/devices/"><img alt="Docs" src="https://img.shields.io/badge/Docs-paeoniaos.com-D62846" /></a>
</p>

<p align="center">
  <a href="PORTING-MATRIX.md">Porting Matrix</a> |
  <a href="https://paeoniaos.com/devices/">Device Portal</a> |
  <a href="https://paeoniaos.com/porting/manifest-schema">Manifest Schema</a> |
  <a href="https://github.com/PaeoniaOS/PaeoniaOS">Hub Repo</a>
</p>

> [!NOTE]
> PaeoniaOS is **not a standalone OS**. This repository stores pure-text manifests and capability flags only (zero proprietary blobs). See [`PaeoniaOS/.github/LEGAL.md`][legal].

## Registered Devices

| Device (`Codename`) | SoC | Stage | Manifest & Silicon |
| :--- | :--- | :--- | :--- |
| Xiaomi 15S Pro (`dijun`) | `xiaomi-xring-o1` | `Stage 3` | [`dijun/`][m-dijun], [xring-o1][x-bsp] |

> [!TIP]
> See [`catalog/devices.json`](catalog/devices.json) (authoritative SSOT) and the generated [`PORTING-MATRIX.md`](PORTING-MATRIX.md) ([简体中文](PORTING-MATRIX.zh-CN.md)) for the complete multi-SoC and device roster.

## Directory Layout

Each registered target lives in `devices/<vendor>/<codename>/`:

| File | Role |
| :--- | :--- |
| `device.yaml` | Declarative manifest validated against `device.schema.json` |
| `capabilities.json` | Hardware capability flags read by `control-center` |
| `tier0-preload.txt` | Hot `>= 64 KiB` libraries kept uncompressed in EROFS |
| `README.md` / `README.zh-CN.md` | Bilingual summary, hardware link, and local checks |

## Local Validation

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -O -B scripts/validate_registry.py --check-matrix
PYTHONDONTWRITEBYTECODE=1 python3 -O -B -m unittest discover -s tests -v
PYTHONDONTWRITEBYTECODE=1 python3 -O -B ../.github/scripts/hygiene_gate.py --root . --profile default
```

> **CI Scope**: Public CI runs the unified org hygiene/DCO 1.1 gate (`PaeoniaOS/.github`), `scripts/validate_registry.py --check-matrix`, and `tests/test_devices_ssot.py`. It does **not** run external JSON-Schema checks (use `PaeoniaOS/builder`), verify private repos, or test hardware.

## References & Credits

- [OpenHarmony][ohos] (`Apache-2.0`), [Linux Kernel Docs][kdocs] (`GPL-2.0-only`), [Android `liblp`][liblp] (`Apache-2.0`), [`erofs-utils`][erofs], [`edk2-msm`][edk2], [Xiaomi MiCode][micode], [Huawei Open Source][hw-oss]
- Full 52-link upstream catalog: [paeoniaos.com/community/references](https://paeoniaos.com/community/references)

## License & Contributing

- Licensed under [Apache-2.0](LICENSE). Commits require DCO 1.1 (`git commit -s`); see [`PaeoniaOS/.github/CONTRIBUTING.md`][contrib]. Independent open-source project, unaffiliated with any hardware vendor.

[legal]: https://github.com/PaeoniaOS/.github/blob/main/LEGAL.md
[contrib]: https://github.com/PaeoniaOS/.github/blob/main/CONTRIBUTING.md
[m-dijun]: devices/xiaomi/dijun/
[x-bsp]: https://github.com/PaeoniaOS-Devices/xiaomi-xring-o1-bsp
[ohos]: https://www.openharmony.cn/
[kdocs]: https://docs.kernel.org/
[liblp]: https://source.android.com/docs/core/ota/dynamic_partitions/implement
[erofs]: https://git.kernel.org/pub/scm/linux/kernel/git/xiang/erofs-utils.git
[edk2]: https://github.com/edk2-porting/edk2-msm
[micode]: https://github.com/MiCode/Xiaomi_Kernel_OpenSource
[hw-oss]: https://consumer.huawei.com/en/opensource/
