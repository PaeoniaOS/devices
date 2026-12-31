# AGENTS.md - PaeoniaOS/devices

## 1. Identity & Real Status
- **Repository**: `PaeoniaOS/devices` (declarative device manifest registry and authoritative bilingual active porting matrix).
- **Project scope**: PaeoniaOS is **not a standalone OS**; this repo holds pure-text manifests and porting status for `11 SoCs / 15 devices` (`2` maintained: `xiaomi/dijun` Stage 3, `huawei/qingyun-l420x` Stage 1; `13` incubating including `xiaomi/dada`, `xiaomi/chopin`, and `xiaomi/tschick`; `PaeoniaOS-Devices` holds `5 public + 55 active private` repos).
- **Status**: Active production registry (`Apache-2.0`, zero proprietary blobs).

## 2. Directory Ownership & Key Symbols
- `devices/<vendor>/<codename>/`: Registered device profiles (`device.yaml`, `capabilities.json`, `tier0-preload.txt`, `README.md`, `README.zh-CN.md`). Reference profile: `devices/xiaomi/dijun/`.
- `PORTING-MATRIX.md` & `PORTING-MATRIX.zh-CN.md`: Bilingual roster covering all `11 SoCs / 15 confirmed devices` and `2+2` repository mappings.
- `scripts/validate_registry.py`: Zero-dep validator (`validate_device_record()`, `validate_all()`) enforcing required files, `zero_remote_blobs: true`, `zero_neverallow: true`, and `ohos-oss` vs `hmos-donor` rules.
- `scripts/check_hygiene.py`: Local zero-blob, secret, path-sanitization, and DCO 1.1 gate.

## 3. Clean-Container Verified Commands & CI Boundary
- `python3 scripts/validate_registry.py`: Validates every `devices/<vendor>/<codename>/` record (`PAEONIA_DEVICES_REGISTRY_PASS`).
- `python3 scripts/check_hygiene.py`: Runs local hygiene and DCO 1.1 checks (`PAEONIA_HYGIENE_GATE=PASS`).
- **CI verifies**: Reusable org hygiene & DCO 1.1 gate, local `check_hygiene.py`, and `validate_registry.py` structural/invariant validation.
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
- Keep PRs in `Draft` until `validate_registry.py`, `check_hygiene.py`, and bilingual `PORTING-MATRIX*.md` / `README*.md` updates pass.
- Never write bare GitHub user handles or org-team mentions in commits, PR bodies, or new docs.
- Preserve Scheme 1 single-maintainer `.github/CODEOWNERS`; never switch it to an org-team entry.
