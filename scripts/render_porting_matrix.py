#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: Apache-2.0
"""Deterministic renderer for PORTING-MATRIX.md and PORTING-MATRIX.zh-CN.md from catalog/devices.json."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

if __package__:
    from . import ssot_common
else:
    import ssot_common  # type: ignore[no-redef]

_GOV_EN = "https://github.com/PaeoniaOS-Devices/.github/blob/main/TEAM-GOVERNANCE.md"
_GOV_ZH = "https://github.com/PaeoniaOS-Devices/.github/blob/main/TEAM-GOVERNANCE.zh-CN.md"
_LEGAL_EN = "https://github.com/PaeoniaOS/.github/blob/main/LEGAL.md"
_LEGAL_ZH = "https://github.com/PaeoniaOS/.github/blob/main/LEGAL.zh-CN.md"
_RFC_URL = "https://github.com/PaeoniaOS/.github/issues/new?template=shared_module_rfc.yml"


def _repo_short_label(repo_slug: str) -> str:
    return repo_slug.split("/", 1)[-1]


def _format_public_repo_cell(dev: dict[str, Any], zh: bool) -> str:
    sep = "、" if zh else ", "
    items: list[str] = []
    if dev.get("bsp_visibility") == "public":
        slug = dev["bsp_repo"]
        items.append(f"[`{_repo_short_label(slug)}`](https://github.com/{slug})")
    if dev.get("kernel_visibility") == "public":
        slug = dev["kernel_repo"]
        items.append(f"[`{_repo_short_label(slug)}`](https://github.com/{slug})")
    if dev.get("manifest_path"):
        label = "清单" if zh else "manifest"
        items.append(f"[{label}]({dev['manifest_path']})")
    if not items:
        return "`private-only`"
    return sep.join(items)


def _format_maintainers(dev: dict[str, Any], zh: bool) -> str:
    sep = "、" if zh else ", "
    return sep.join(f"`@{m}`" for m in dev["maintainers"])


def _format_repo_token(repo_slug: str, visibility: str) -> str:
    short = _repo_short_label(repo_slug)
    if visibility == "public":
        return f"[`{short}`](https://github.com/{repo_slug})"
    return f"`{short}`"


def _format_device_note(dev: dict[str, Any], zh: bool) -> str:
    maint = _format_maintainers(dev, zh)
    note_text = dev["notes_zh"] if zh else dev["notes"]
    bsp = _format_repo_token(dev["bsp_repo"], dev["bsp_visibility"])
    kern = _format_repo_token(dev["kernel_repo"], dev["kernel_visibility"])
    overlay = _format_repo_token(dev["overlay_repo"], dev["overlay_visibility"])
    fw = f"`{_repo_short_label(dev['firmware_repo'])}`"

    ext_clause = ""
    ext = dev.get("external_upstream")
    if isinstance(ext, dict):
        ext_label = f"{ext['org']}/{ext['repo']}"
        if zh:
            ext_clause = f"外部联邦上游：[`{ext_label}`]({ext['url']})。"
        else:
            ext_clause = f" Federated upstream: [`{ext_label}`]({ext['url']})."

    common_clause = ""
    if dev.get("common_repo"):
        common_short = f"`{dev['common_repo']}`"
        if zh:
            common_clause = f"；共享私有 {common_short}"
        else:
            common_clause = f"; shares private {common_short}"

    if zh:
        return (
            f"- **`{dev['id']}`**（`{dev['form_factor']}`，{maint}）：{note_text}"
            f"仓库分层：BSP {bsp}、内核 {kern}、覆盖层 {overlay}、永久私有固件 {fw}{common_clause}。{ext_clause}"
        )
    return (
        f"- **`{dev['id']}`** (`{dev['form_factor']}`, {maint}): {note_text}"
        f" Repos: BSP {bsp}, kernel {kern}, overlay {overlay}, permanent-private firmware {fw}{common_clause}.{ext_clause}"
    )


def _render_matrix_zh(catalog: dict[str, Any]) -> list[str]:
    socs: list[dict[str, Any]] = catalog["socs"]
    devices: list[dict[str, Any]] = catalog["devices"]
    candidates: list[dict[str, Any]] = catalog.get("candidates", [])
    pools: list[dict[str, Any]] = catalog.get("shared_pools", [])
    maintained = [d for d in devices if d.get("maintained")]
    community = [d for d in devices if not d.get("maintained")]

    lines = [
        "[English](PORTING-MATRIX.md) | **简体中文**",
        "",
        "<!-- Generated from catalog/devices.json by scripts/render_porting_matrix.py. Do not edit manually. -->",
        "",
        f"# PaeoniaOS 全员在研设备花名册（{len(socs)} 大芯片组 / {len(devices)} 台确认机型）",
        "",
        (
            f"PaeoniaOS 将 HarmonyOS 与 OpenHarmony 移植到非原生硬件（并非独立操作系统）。每台设备均采用 `2+2` 仓库分层（`<芯片厂商>-<芯片>-{{bsp,kernel}}` + `<品牌>-<代号>-{{overlay,firmware}}`）。私有孵化仓与永久私有固件仓一律仅以行内代码标注（零外网 404 链接）。权威数据源：[`catalog/devices.json`](catalog/devices.json)，治理与合规详见 [`TEAM-GOVERNANCE.zh-CN.md`]({_GOV_ZH}) 与 [`LEGAL.zh-CN.md`]({_LEGAL_ZH})。"
        ),
        "",
        f"## 1. 主力实机维护（{len(maintained)} 台）",
        "",
        "| 机型（代号） | 芯片平台 | 阶段 | 公开仓库 |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for dev in maintained:
        lines.append(
            f"| {dev['model_zh']}（`{dev['codename']}`） | `{dev['soc_label']}` | `{dev['stage_short_zh']}` | {_format_public_repo_cell(dev, True)} |"
        )
    lines.extend([
        "",
        f"## 2. 社区与孵化设备（{len(community)} 台）",
        "",
        "| 机型（代号） | 芯片平台 | 阶段 | 维护者 |",
        "| :--- | :--- | :--- | :--- |",
    ])
    for dev in community:
        lines.append(
            f"| {dev['model_zh']}（`{dev['codename']}`） | `{dev['soc_label']}` | `{dev['stage_short_zh']}` | {_format_maintainers(dev, True)} |"
        )
    lines.extend(["", "## 3. 各机型实况与 `2+2` 仓库明细（Notes）", ""])
    for dev in devices:
        lines.append(_format_device_note(dev, True))
    lines.extend([
        "- **组织内互看权限**：`PaeoniaOS-Devices` 移植成员对全部私有孵化仓享有只读 `triage` 权限；外部开发者完全自主决定代码迁入节奏并保留原始 Git 署名。",
        "",
        "## 4. 待核实候选机型",
        "",
        "| 代号 | 机型名称 | 芯片平台 | 当前状态 |",
        "| :--- | :--- | :--- | :--- |",
    ])
    for cand in candidates:
        lines.append(
            f"| `{cand['codename']}` | {cand['model_zh']} | `{cand['soc_label']}` | {cand['status_zh']} |"
        )
    lines.extend([
        "",
        "## 5. 跨芯片公共复用池",
        "",
        "| 公共复用池 | 可见性与许可 | 覆盖范围 |",
        "| :--- | :--- | :--- |",
    ])
    for pool in pools:
        name_cell = (
            f"[`{pool['id']}`](https://github.com/{pool['repo']})"
            if pool["visibility"] == "public"
            else f"`{pool['id']}`"
        )
        vis_zh = "公开" if pool["visibility"] == "public" else "私有"
        status_part = f"，`{pool['status_zh']}`" if pool["status_zh"] != "活跃" else ""
        lines.append(f"| {name_cell} | {vis_zh}（`{pool['license']}`{status_part}） | {pool['scope_zh']} |")
    lines.extend([
        "",
        "### 跨芯片公共模块认领流程",
        "",
        f"1. 动工前提交 [跨芯片公共模块认领防撞卡（RFC）]({_RFC_URL})，避免重复实现。",
        "2. 与目标池维护者对齐接口后，提交附带 DCO 1.1 签署（`git commit -s`）的纯源码 PR。",
    ])
    return lines


def _render_matrix_en(catalog: dict[str, Any]) -> list[str]:
    socs: list[dict[str, Any]] = catalog["socs"]
    devices: list[dict[str, Any]] = catalog["devices"]
    candidates: list[dict[str, Any]] = catalog.get("candidates", [])
    pools: list[dict[str, Any]] = catalog.get("shared_pools", [])
    maintained = [d for d in devices if d.get("maintained")]
    community = [d for d in devices if not d.get("maintained")]

    lines = [
        "**English** | [简体中文](PORTING-MATRIX.zh-CN.md)",
        "",
        "<!-- Generated from catalog/devices.json by scripts/render_porting_matrix.py. Do not edit manually. -->",
        "",
        f"# PaeoniaOS Active Porting Matrix ({len(socs)} Chipsets / {len(devices)} Devices)",
        "",
        (
            f"PaeoniaOS ports HarmonyOS and OpenHarmony to non-native hardware (not a standalone OS). Every device uses the `2+2` repository layout (`<vendor>-<soc>-{{bsp,kernel}}` + `<brand>-<codename>-{{overlay,firmware}}`). Private incubation and permanent-private firmware repos are rendered in inline code only (zero public 404 links). Authoritative source: [`catalog/devices.json`](catalog/devices.json); see [`TEAM-GOVERNANCE.md`]({_GOV_EN}) and [`LEGAL.md`]({_LEGAL_EN})."
        ),
        "",
        f"## 1. Actively Maintained Hardware ({len(maintained)} Devices)",
        "",
        "| Device (`Codename`) | SoC | Stage | Public Repos |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for dev in maintained:
        lines.append(
            f"| {dev['model']} (`{dev['codename']}`) | `{dev['soc_label']}` | `{dev['stage_short']}` | {_format_public_repo_cell(dev, False)} |"
        )
    lines.extend([
        "",
        f"## 2. Community & Incubating Devices ({len(community)} Devices)",
        "",
        "| Device (`Codename`) | SoC | Stage | Maintainer |",
        "| :--- | :--- | :--- | :--- |",
    ])
    for dev in community:
        lines.append(
            f"| {dev['model']} (`{dev['codename']}`) | `{dev['soc_label']}` | `{dev['stage_short']}` | {_format_maintainers(dev, False)} |"
        )
    lines.extend(["", "## 3. Device Notes & `2+2` Repository Details", ""])
    for dev in devices:
        lines.append(_format_device_note(dev, False))
    lines.extend([
        "- **Member read access**: All porting members of `PaeoniaOS-Devices` hold read-only `triage` access across private incubation repositories; external developers keep full autonomy over code migration and Git authorship.",
        "",
        "## 4. Candidate Devices Pending Verification",
        "",
        "| Codename | Device Model | SoC | Status |",
        "| :--- | :--- | :--- | :--- |",
    ])
    for cand in candidates:
        lines.append(
            f"| `{cand['codename']}` | {cand['model']} | `{cand['soc_label']}` | {cand['status']} |"
        )
    lines.extend([
        "",
        "## 5. Cross-Silicon Shared Reuse Pools",
        "",
        "| Shared Pool | Visibility & License | Scope |",
        "| :--- | :--- | :--- |",
    ])
    for pool in pools:
        name_cell = (
            f"[`{pool['id']}`](https://github.com/{pool['repo']})"
            if pool["visibility"] == "public"
            else f"`{pool['id']}`"
        )
        vis_en = "Public" if pool["visibility"] == "public" else "Private"
        status_part = f", `{pool['status']}`" if pool["status"] != "active" else ""
        lines.append(f"| {name_cell} | {vis_en} (`{pool['license']}`{status_part}) | {pool['scope']} |")
    lines.extend([
        "",
        "### Claiming a Shared Module",
        "",
        f"1. Open a [Shared Module Claim / RFC]({_RFC_URL}) before coding to prevent duplicate effort.",
        "2. Align interfaces with the pool maintainers and submit clean-source DCO 1.1 (`git commit -s`) PRs.",
    ])
    return lines


def render_matrix(catalog: dict[str, Any], *, zh: bool = False) -> str:
    """Render deterministic Markdown porting matrix (EN or ZH) from validated catalog."""
    lines = _render_matrix_zh(catalog) if zh else _render_matrix_en(catalog)
    output = "\n".join(lines) + "\n"
    if ssot_common.contains_middle_dot(output):
        raise ssot_common.SSOTError("Rendered porting matrix contains forbidden middle dot character")
    return output


def check_or_write_matrices(catalog_path: Path, out_dir: Path, *, check: bool = False, root: Path | None = None) -> list[str]:
    """Generate or drift-check PORTING-MATRIX.md and PORTING-MATRIX.zh-CN.md."""
    catalog = ssot_common.read_json_safe(catalog_path, root=root)
    errors = ssot_common.validate_catalog_data(catalog)
    if errors:
        return errors

    targets = (
        (out_dir / "PORTING-MATRIX.md", render_matrix(catalog, zh=False)),
        (out_dir / "PORTING-MATRIX.zh-CN.md", render_matrix(catalog, zh=True)),
    )
    drift: list[str] = []
    for target, expected in targets:
        safe_target = ssot_common.ensure_safe_path(root, target) if root is not None else ssot_common.reject_symlink_path(target)
        if check:
            if not safe_target.is_file():
                drift.append(f"missing_matrix:{safe_target.name}")
                continue
            actual = safe_target.read_text(encoding="utf-8")
            if actual != expected:
                drift.append(f"matrix_drift:{safe_target.name}")
        else:
            ssot_common.atomic_write_text(safe_target, expected, root=root)
    return drift


def main(argv: list[str] | None = None) -> int:
    default_root = Path(__file__).resolve().parents[1]
    ap = argparse.ArgumentParser(description="Render or check PORTING-MATRIX*.md from catalog/devices.json")
    ap.add_argument("--catalog", type=Path, default=default_root / "catalog" / "devices.json", help="Path to devices.json")
    ap.add_argument("--out-dir", type=Path, default=default_root, help="Output directory for PORTING-MATRIX*.md")
    ap.add_argument("--check", action="store_true", help="Fail if generated output differs from files on disk")
    args = ap.parse_args(argv)
    try:
        issues = check_or_write_matrices(args.catalog, args.out_dir, check=args.check)
    except ssot_common.SSOTError as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    if issues:
        for item in issues:
            print(f"FAIL: {item}", file=sys.stderr)
        return 1
    mode = "CHECK_PASS" if args.check else "RENDER_PASS"
    print(f"PAEONIA_PORTING_MATRIX_{mode}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
