#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: Apache-2.0
"""Zero-dependency registry and SSOT catalog validator for PaeoniaOS/devices."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any

if __package__:
    from . import render_porting_matrix, ssot_common
else:
    import render_porting_matrix  # type: ignore[no-redef]
    import ssot_common  # type: ignore[no-redef]

_ALLOWED_TOP_LAYERS = frozenset({"ohos-oss", "hmos-donor"})
_ALLOWED_SYSTEM_PATCH_MODES = frozenset({"bind-mount", "repack", "hybrid"})
_ALLOWED_UNPACKERS = frozenset({"native", "haucet-readonly"})
_ALLOWED_CONTAINER_BACKENDS = frozenset({"donor-android-container", "waydroid-lepton-oss", "none"})
_HAUCET_ALLOWED_SUBCOMMANDS = frozenset({
    "online",
    "unpack",
    "partition-info",
    "oeminfo",
    "entropy",
})
_NATIVE_ALLOWED_SUBCOMMANDS = frozenset({
    "inspect",
    "unpack",
    "verify",
    "partition-info",
    "entropy",
})
_DANGEROUS_SUBCMD_PHRASES = (
    "erofs repack",
    "ramdisk repack",
    "flash-script",
)
_DANGEROUS_SUBCMD_WORD_RE = re.compile(r"\b(?:fastboot|vcom|repack|cpio|flash)\b")


def _parse_scalar(val: str) -> Any:
    val = val.strip()
    if not val:
        return ""
    if val == "[]":
        return []
    if val.startswith("[") and val.endswith("]"):
        inner = val[1:-1].strip()
        if not inner:
            return []
        return [_parse_scalar(item) for item in inner.split(",")]
    if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
        return val[1:-1]
    low = val.lower()
    if low == "true":
        return True
    if low == "false":
        return False
    try:
        return float(val) if "." in val else int(val)
    except ValueError:
        return val


def _validate_unpacker_subcommands(rec: dict[str, Any], rel: str, errors: list[str]) -> None:
    if "unpacker_subcommands" not in rec:
        return
    subcmds = rec["unpacker_subcommands"]
    if not isinstance(subcmds, list) or not all(isinstance(x, str) for x in subcmds):
        errors.append(f"{rel}: unpacker_subcommands must be a list of strings")
        return
    unpacker = rec.get("unpacker")
    allowed = _HAUCET_ALLOWED_SUBCOMMANDS if unpacker == "haucet-readonly" else _NATIVE_ALLOWED_SUBCOMMANDS
    if unpacker not in (None, "native", "haucet-readonly"):
        return
    mode_name = unpacker or "native"
    for idx, raw_cmd in enumerate(subcmds):
        norm = " ".join(raw_cmd.strip().lower().split())
        dangerous = any(p in norm for p in _DANGEROUS_SUBCMD_PHRASES) or bool(_DANGEROUS_SUBCMD_WORD_RE.search(norm))
        if dangerous or norm not in allowed:
            errors.append(
                f"{rel}: unpacker_subcommands[{idx}] ({raw_cmd!r}) is disallowed under {mode_name} "
                f"(allowed: {sorted(allowed)})"
            )


def _validate_ohos_oss_rules(rec: dict[str, Any], rel: str, errors: list[str]) -> None:
    if rec.get("top_layer") != "ohos-oss":
        return
    if rec.get("container_backend") == "donor-android-container":
        errors.append(f"{rel}: top_layer 'ohos-oss' forbids container_backend 'donor-android-container'")
    if rec.get("unpacker") == "haucet-readonly":
        errors.append(f"{rel}: top_layer 'ohos-oss' forbids unpacker 'haucet-readonly'")
    byof_obj = rec.get("byof_inputs", {})
    byof_parts = byof_obj.get("local_partitions", []) if isinstance(byof_obj, dict) else []
    if byof_parts:
        errors.append(f"{rel}: top_layer 'ohos-oss' requires empty byof_inputs.local_partitions ([])")
    sidecar_obj = rec.get("sidecar", {})
    if isinstance(sidecar_obj, dict):
        if sidecar_obj.get("enabled") is True:
            errors.append(f"{rel}: top_layer 'ohos-oss' requires sidecar.enabled=false")
        if isinstance(sidecar_obj.get("services"), list) and len(sidecar_obj["services"]) > 0:
            errors.append(f"{rel}: top_layer 'ohos-oss' requires empty sidecar.services ([])")


def validate_device_record(rec: dict[str, Any], rel: str, vendor_slug: str, codename: str) -> list[str]:
    errors: list[str] = []
    dev = rec.get("device", {})
    if str(dev.get("vendor", "")).lower() != vendor_slug:
        errors.append(f"{rel}: device.vendor ({dev.get('vendor')}) != dir vendor ({vendor_slug})")
    if dev.get("codename") != codename:
        errors.append(f"{rel}: device.codename ({dev.get('codename')}) != dir codename ({codename})")
    if rec.get("engineering_stage") not in {"stage-0", "stage-1", "stage-2", "stage-3", "stage-4"}:
        errors.append(f"{rel}: engineering_stage must be one of stage-0..stage-4")
    if rec.get("byof_inputs", {}).get("zero_remote_blobs") is not True:
        errors.append(f"{rel}: byof_inputs.zero_remote_blobs must be true")
    if rec.get("selinux", {}).get("zero_neverallow") is not True:
        errors.append(f"{rel}: selinux.zero_neverallow must be true")
    soc = rec.get("soc", {})
    if not str(soc.get("bsp_repo", "")).startswith("PaeoniaOS-Devices/"):
        errors.append(f"{rel}: soc.bsp_repo must point to PaeoniaOS-Devices/*")
    if not str(soc.get("kernel_repo", "")).startswith("PaeoniaOS-Devices/"):
        errors.append(f"{rel}: soc.kernel_repo must point to PaeoniaOS-Devices/*")
    if isinstance(soc, dict) and "external_upstream" in soc:
        errors.extend(ssot_common.validate_external_upstream(soc["external_upstream"], f"{rel}.soc"))
    compat = rec.get("compatibility", {})
    if not compat.get("core_min_version") or not compat.get("builder_min_version"):
        errors.append(f"{rel}: compatibility.core_min_version and builder_min_version required")

    for field, allowed in (
        ("top_layer", _ALLOWED_TOP_LAYERS),
        ("system_patch_mode", _ALLOWED_SYSTEM_PATCH_MODES),
        ("unpacker", _ALLOWED_UNPACKERS),
        ("container_backend", _ALLOWED_CONTAINER_BACKENDS),
    ):
        if field in rec:
            val = rec[field]
            if not isinstance(val, str) or val not in allowed:
                errors.append(f"{rel}: {field} must be one of {sorted(allowed)} (got {val!r})")

    _validate_unpacker_subcommands(rec, rel, errors)
    _validate_ohos_oss_rules(rec, rel, errors)
    return errors


def _load_simple_yaml(path: Path) -> dict[str, Any]:
    lines: list[tuple[int, str]] = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        no_comment = raw.split("#", 1)[0].rstrip()
        if not no_comment.strip() or no_comment.strip() == "---":
            continue
        lines.append((len(no_comment) - len(no_comment.lstrip(" ")), no_comment.strip()))

    def parse(pos: int, base: int) -> tuple[Any, int]:
        if pos >= len(lines):
            return {}, pos
        if lines[pos][1].startswith("- "):
            arr: list[Any] = []
            while pos < len(lines) and lines[pos][0] >= base and lines[pos][1].startswith("- "):
                arr.append(_parse_scalar(lines[pos][1][2:].strip()))
                pos += 1
            return arr, pos
        obj: dict[str, Any] = {}
        while pos < len(lines) and lines[pos][0] >= base and not lines[pos][1].startswith("- "):
            ind, txt = lines[pos]
            if ":" not in txt:
                break
            k, rest = txt.split(":", 1)
            pos += 1
            if rest.strip():
                obj[k.strip()] = _parse_scalar(rest)
            elif pos < len(lines) and lines[pos][0] > ind:
                val, pos = parse(pos, lines[pos][0])
                obj[k.strip()] = val
            else:
                obj[k.strip()] = {}
        return obj, pos

    data, _ = parse(0, 0)
    if not isinstance(data, dict):
        raise ValueError(f"{path}: expected mapping")
    return data


def _validate_single_device_dir(
    root: Path,
    vendor_slug: str,
    dev_dir: Path,
    catalog_device_ids: set[str],
    errors: list[str],
) -> None:
    codename = dev_dir.name
    dev_id = f"{vendor_slug}/{codename}"
    rel = dev_dir.relative_to(root).as_posix()
    if catalog_device_ids and dev_id not in catalog_device_ids:
        errors.append(f"{rel}: registered device {dev_id!r} missing from catalog/devices.json")
    for req in ("device.yaml", "capabilities.json", "tier0-preload.txt", "README.md", "README.zh-CN.md"):
        if not (dev_dir / req).is_file():
            errors.append(f"{rel}: missing required file {req}")
    dy = dev_dir / "device.yaml"
    if dy.is_file():
        rec = _load_simple_yaml(ssot_common.ensure_safe_path(root, dy))
        errors.extend(validate_device_record(rec, rel, vendor_slug, codename))
    cj = dev_dir / "capabilities.json"
    if cj.is_file():
        caps = ssot_common.read_json_safe(cj, root=root)
        if caps.get("codename") != codename:
            errors.append(f"{rel}: capabilities.json codename mismatch")


def _validate_registered_dirs(root: Path, catalog_device_ids: set[str], errors: list[str]) -> int:
    devices_root = root / "devices"
    if not devices_root.is_dir():
        errors.append("missing devices/ directory")
        return 0
    checked = 0
    for vendor_dir in sorted(p for p in devices_root.iterdir() if p.is_dir()):
        vendor_slug = vendor_dir.name
        if not re.match(r"^[a-z0-9-]+$", vendor_slug):
            errors.append(f"invalid_vendor_slug:{vendor_slug}")
        for dev_dir in sorted(p for p in vendor_dir.iterdir() if p.is_dir()):
            checked += 1
            _validate_single_device_dir(root, vendor_slug, dev_dir, catalog_device_ids, errors)
    if checked == 0:
        errors.append("no_devices_registered")
    return checked


def validate_all(root: Path, *, catalog_path: Path | None = None, check_matrix: bool = False) -> int:
    errors: list[str] = []
    cat_path = catalog_path or (root / "catalog" / "devices.json")
    catalog_device_ids: set[str] = set()
    catalog_count = 0
    soc_count = 0

    try:
        catalog = ssot_common.read_json_safe(cat_path, root=root if catalog_path is None else None)
    except ssot_common.SSOTError as exc:
        errors.append(f"catalog_load_error:{exc}")
        catalog = None

    if catalog is not None:
        errors.extend(ssot_common.validate_catalog_data(catalog))
        soc_count = len(catalog.get("socs", [])) if isinstance(catalog.get("socs"), list) else 0
        raw_devs = catalog.get("devices", [])
        if isinstance(raw_devs, list):
            catalog_count = len(raw_devs)
            catalog_device_ids = {d["id"] for d in raw_devs if isinstance(d, dict) and isinstance(d.get("id"), str)}
        if check_matrix:
            try:
                errors.extend(
                    render_porting_matrix.check_or_write_matrices(
                        cat_path, root, check=True, root=root if catalog_path is None else None
                    )
                )
            except ssot_common.SSOTError as exc:
                errors.append(f"matrix_check_error:{exc}")

    checked = _validate_registered_dirs(root, catalog_device_ids, errors)
    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1
    print(f"PAEONIA_DEVICES_REGISTRY_PASS profiles={checked} socs={soc_count} catalog_devices={catalog_count}")
    return 0


def main(argv: list[str] | None = None) -> int:
    default_root = Path(__file__).resolve().parents[1]
    ap = argparse.ArgumentParser(description="Validate PaeoniaOS/devices manifests, SSOT catalog, and porting matrix")
    ap.add_argument("--root", type=Path, default=default_root, help="Repository root directory")
    ap.add_argument("--catalog", type=Path, default=None, help="Optional override path for catalog/devices.json")
    ap.add_argument("--check-matrix", action="store_true", help="Verify PORTING-MATRIX*.md matches catalog/devices.json")
    args = ap.parse_args(argv)
    return validate_all(args.root.resolve(), catalog_path=args.catalog, check_matrix=args.check_matrix)


if __name__ == "__main__":
    raise SystemExit(main())
