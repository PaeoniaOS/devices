# AGENTS.md - PaeoniaOS/devices

## 1. Identity & Real Status
- **Repository**: `PaeoniaOS/devices` (declarative device manifest registry and authoritative bilingual active porting matrix).
- **Project scope**: PaeoniaOS is **not a standalone OS**; this repo holds the authoritative device catalog (`catalog/devices.json`), declarative pure-text manifests under `devices/<vendor>/<codename>/`, and generated bilingual porting matrices (`PORTING-MATRIX*.md`). Live chipset and device counts are always derived from `catalog/devices.json`.
- **Status**: Active production registry (`Apache-2.0`, zero proprietary blobs).

## 2. Directory Ownership & Key Symbols
- `catalog/devices.json` & `catalog/devices.schema.json`: Single source of truth for silicon platforms, confirmed devices (with optional federated `external_upstream`), candidates, shared reuse pools, and public ecosystem metadata.
- `devices/<vendor>/<codename>/`: Registered device profiles (`device.yaml`, `capabilities.json`, `tier0-preload.txt`, `README.md`, `README.zh-CN.md`). Reference profile: `devices/xiaomi/dijun/`.
- `PORTING-MATRIX.md` & `PORTING-MATRIX.zh-CN.md`: Generated bilingual roster rendered deterministically from `catalog/devices.json` via `scripts/render_porting_matrix.py`.
- `scripts/ssot_common.py`, `scripts/render_porting_matrix.py`, `scripts/validate_registry.py`: PEP 420 flat modules (zero `__init__.py`, zero bare `assert`, zero `sys.path` mutation) enforcing path/symlink safety, atomic writes, catalog/registry invariants, and matrix drift checks.

## 3. Clean-Container Verified Commands & CI Boundary
- `PYTHONDONTWRITEBYTECODE=1 python3 -O -B scripts/validate_registry.py --check-matrix`: Validates `catalog/devices.json`, every `devices/<vendor>/<codename>/` record, and zero drift in `PORTING-MATRIX*.md`.
- `PYTHONDONTWRITEBYTECODE=1 python3 -O -B -m unittest discover -s tests -v`: Runs SSOT unit tests (`tests/test_devices_ssot.py`).
- `PYTHONDONTWRITEBYTECODE=1 python3 -O -B ../.github/scripts/hygiene_gate.py --root . --profile default`: Runs unified organization hygiene and DCO 1.1 checks (`PAEONIA_HYGIENE_GATE=PASS`; or use `./paeonia hygiene --target .`).
- **CI verifies**: Reusable org hygiene & DCO 1.1 gate (`PaeoniaOS/.github`), `validate_registry.py --check-matrix`, and `tests/test_devices_ssot.py`.
- **CI does NOT verify**: On-device hardware capabilities, kernel/BSP builds, `device.schema.json` external JSON-Schema validation (run via `PaeoniaOS/builder`), or private repo access.

## 4. Hard Invariants
- **DCO 1.1**: Every non-merge commit requires `Signed-off-by:` (`git commit -s`).
- **SPDX firewall**: Repository code and manifests are `Apache-2.0`; never commit compiled binaries, firmware, or `GPL-*` sources.
- **Manifest invariants**: `byof_inputs.zero_remote_blobs: true` and `selinux.zero_neverallow: true` are mandatory; `soc.{bsp,kernel}_repo` must start with `PaeoniaOS-Devices/`.
- **Cross-repo sync**: Keep `PORTING-MATRIX*.md` and `devices/` aligned with `PaeoniaOS/PaeoniaOS/manifests/devices.toml`, `PaeoniaOS/docs`, and `PaeoniaOS-Devices/.github/profile/README*.md`.
- **Zero-blob & hygiene**: Render private repos (`*-overlay`, `*-firmware`, `qualcomm-common`) as inline code only (zero 404 hyperlinks), zero personal `/home/<user>/` paths, zero middle dots (`U+00B7`/`U+30FB`).

## 5. Anti-Hallucination & Known Limits
- `devices/` only holds profiles that have graduated to a structured `device.yaml` (`devices/xiaomi/dijun/`); incubating targets live in `PORTING-MATRIX*.md` until Stage 1+ manifests are submitted.
- Under `top_layer: "ohos-oss"`, `validate_registry.py` rejects `haucet-readonly`, `donor-android-container`, non-empty `local_partitions`, and `sidecar.enabled: true`.
- `unpacker_subcommands` forbids `fastboot`, `vcom`, `repack`, `cpio`, `erofs repack`, `ramdisk repack`, and `flash-script`.

## 6. PR Discipline
- Keep PRs in `Draft` until `validate_registry.py`, the unified `PaeoniaOS/.github` hygiene gate, and bilingual `PORTING-MATRIX*.md` / `README*.md` updates pass.
- Never write bare GitHub user handles or org-team mentions in commits, PR bodies, or new docs.
- Preserve Scheme 1 single-maintainer `.github/CODEOWNERS`; never switch it to an org-team entry.
