#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: Apache-2.0
"""Unit tests for PaeoniaOS/devices SSOT catalog, renderer, and safety guards."""

from __future__ import annotations

import copy
import json
import os
import re
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts import render_porting_matrix, ssot_common, validate_registry

REPO_ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = REPO_ROOT / "catalog" / "devices.json"


def _minimal_catalog() -> dict:
    return {
        "schema_version": 1,
        "ecosystem": {
            "organizations": {"core": "PaeoniaOS", "devices": "PaeoniaOS-Devices"},
            "core_repos": [],
            "device_org_meta": {},
            "silicon_public_repos": [],
        },
        "socs": [
            {
                "id": "demo-soc1",
                "vendor": "demo",
                "label": "DEMO1",
                "name": "Demo SoC 1",
                "name_zh": "示例芯片 1",
                "family": "demo-soc1",
                "ws_family": "demo-soc1",
                "ohos_soc_name": "soc1",
                "team": "PaeoniaOS-Devices/team-demo-soc1",
                "bsp_repo": "PaeoniaOS-Devices/demo-soc1-bsp",
                "bsp_visibility": "public",
                "kernel_repo": "PaeoniaOS-Devices/demo-soc1-kernel",
                "kernel_visibility": "public",
            }
        ],
        "devices": [
            {
                "id": "demo/board1",
                "vendor": "demo",
                "codename": "board1",
                "model": "Demo Board 1",
                "model_zh": "示例板卡 1",
                "form_factor": "sbc",
                "soc": "demo-soc1",
                "soc_label": "DEMO1",
                "status_tier": "stage3",
                "maintained": True,
                "stage_code": "stage-3",
                "stage": "Stage 3 (Verified)",
                "stage_zh": "Stage 3（已验证）",
                "stage_short": "Stage 3",
                "stage_short_zh": "Stage 3",
                "team": "PaeoniaOS-Devices/team-demo-soc1",
                "maintainers": ["demo-dev"],
                "bsp_repo": "PaeoniaOS-Devices/demo-soc1-bsp",
                "bsp_visibility": "public",
                "kernel_repo": "PaeoniaOS-Devices/demo-soc1-kernel",
                "kernel_visibility": "public",
                "overlay_repo": "PaeoniaOS-Devices/demo-board1-overlay",
                "overlay_visibility": "private",
                "firmware_repo": "PaeoniaOS-Devices/demo-board1-firmware",
                "firmware_visibility": "permanent-private",
                "notes": "Demo device note.",
                "notes_zh": "示例设备说明。",
            }
        ],
        "candidates": [],
        "shared_pools": [],
    }


def _assert_tables_balanced(tc: unittest.TestCase, markdown_text: str) -> None:
    expected_cols: int | None = None
    for idx, line in enumerate(markdown_text.splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith("|") and stripped.endswith("|"):
            cols = len(stripped.split("|")) - 2
            if expected_cols is None:
                expected_cols = cols
            else:
                tc.assertEqual(cols, expected_cols, f"Unbalanced table at line {idx}: {line}")
        else:
            expected_cols = None


class TestDevicesSSOT(unittest.TestCase):
    def test_live_catalog_and_registry_pass(self) -> None:
        catalog = ssot_common.read_json_safe(CATALOG_PATH, root=REPO_ROOT)
        self.assertEqual(ssot_common.validate_catalog_data(catalog), [])
        self.assertEqual(len(catalog["socs"]), 11)
        self.assertEqual(len(catalog["devices"]), 15)
        self.assertEqual(len(catalog["candidates"]), 2)
        self.assertEqual(len(catalog["shared_pools"]), 3)
        self.assertEqual(validate_registry.validate_all(REPO_ROOT, check_matrix=True), 0)

    def test_rendered_matrices_zero_private_links_and_balanced_tables(self) -> None:
        catalog = ssot_common.read_json_safe(CATALOG_PATH, root=REPO_ROOT)
        for zh in (False, True):
            md = render_porting_matrix.render_matrix(catalog, zh=zh)
            self.assertFalse(ssot_common.contains_middle_dot(md))
            _assert_tables_balanced(self, md)
            # No private incubation, overlay, firmware, or qualcomm-common clickable links.
            self.assertNotRegex(md, r"https://github\.com/PaeoniaOS-Devices/[A-Za-z0-9._-]+-(?:overlay|firmware)")
            self.assertNotIn("https://github.com/PaeoniaOS-Devices/qualcomm-common", md)
            self.assertNotIn("https://github.com/PaeoniaOS-Devices/qualcomm-sm8850", md)

    def test_external_upstream_valid_and_rendered(self) -> None:
        cat = _minimal_catalog()
        cat["devices"][0]["external_upstream"] = {
            "org": "community-port",
            "repo": "demo-board1-ohos",
            "url": "https://github.com/community-port/demo-board1-ohos",
            "ref": "main",
            "notes": "Upstream community mirror",
        }
        self.assertEqual(ssot_common.validate_catalog_data(cat), [])
        en_md = render_porting_matrix.render_matrix(cat, zh=False)
        zh_md = render_porting_matrix.render_matrix(cat, zh=True)
        self.assertIn("https://github.com/community-port/demo-board1-ohos", en_md)
        self.assertIn("https://github.com/community-port/demo-board1-ohos", zh_md)

    def test_negative_catalog_validation_cases(self) -> None:
        # Duplicate device ID
        dup_dev = _minimal_catalog()
        dup_dev["devices"].append(copy.deepcopy(dup_dev["devices"][0]))
        self.assertTrue(any("duplicate device id" in e for e in ssot_common.validate_catalog_data(dup_dev)))

        # Missing SoC FK
        bad_fk = _minimal_catalog()
        bad_fk["devices"][0]["soc"] = "nonexistent-soc"
        self.assertTrue(any("unknown soc foreign key" in e for e in ssot_common.validate_catalog_data(bad_fk)))

        # Invalid firmware visibility
        bad_fw = _minimal_catalog()
        bad_fw["devices"][0]["firmware_visibility"] = "public"
        self.assertTrue(any("permanent-private" in e for e in ssot_common.validate_catalog_data(bad_fw)))

        # Invalid external_upstream URLs / refs / private leaks (including .git and trailing-slash bypasses)
        bad_upstreams = [
            {"org": "ext", "repo": "r", "url": "http://github.com/ext/r"},
            {"org": "ext", "repo": "r", "url": "https://user:pass@github.com/ext/r"},
            {"org": "ext", "repo": "r", "url": "https://github.com/ext/r", "ref": "-badref"},
            {"org": "ext", "repo": "r", "url": "https://github.com/ext/r", "ref": "main..dev"},
            {"org": "ext", "repo": "r", "url": "https://github.com/ExampleOrg/demo-firmware.git/"},
            {"org": "ext", "repo": "r", "url": "https://github.com/ExampleOrg/demo-overlay.git"},
            {"org": "ext", "repo": "r", "url": "https://github.com/ExampleOrg/demo-private/"},
            {"org": "ext", "repo": "r", "url": "https://github.com/ExampleOrg/demo-dev.git/"},
            {"org": "ext", "repo": "r", "url": "https://github.com/ExampleOrg/qualcomm-common.git/"},
            {"org": "ext", "repo": "r", "url": "https://github.com/ExampleOrg/demo%2dfirmware/"},
            {"org": "ext", "repo": "demo-firmware", "url": "https://github.com/ext/public-repo"},
            {"org": "ext", "repo": "r", "url": "https://github.com/ext/r", "notes": "bad\x07ctrl"},
            "not-an-object",
        ]
        for bad_ext in bad_upstreams:
            cat = _minimal_catalog()
            cat["devices"][0]["external_upstream"] = bad_ext
            errs = ssot_common.validate_catalog_data(cat)
            self.assertTrue(errs, f"Expected failure for device external_upstream {bad_ext!r}")
            cat_soc = _minimal_catalog()
            cat_soc["socs"][0]["external_upstream"] = bad_ext
            errs_soc = ssot_common.validate_catalog_data(cat_soc)
            self.assertTrue(errs_soc, f"Expected failure for soc external_upstream {bad_ext!r}")

        # Forbidden middle dot
        bad_dot = _minimal_catalog()
        bad_dot["devices"][0]["notes"] = "Bad \u00b7 dot"
        self.assertTrue(any("middle dot" in e for e in ssot_common.validate_catalog_data(bad_dot)))

    def test_malformed_json_path_traversal_and_symlink_rejection(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir) / "repo"
            outside = Path(tmpdir) / "outside.json"
            root.mkdir()
            outside.write_text('{"schema_version": 1}', encoding="utf-8")

            bad_json = root / "bad.json"
            bad_json.write_text("{not valid json", encoding="utf-8")
            with self.assertRaises(ssot_common.SSOTError):
                ssot_common.read_json_safe(bad_json, root=root)

            # Path traversal rejected
            with self.assertRaises(ssot_common.SSOTError):
                ssot_common.read_json_safe(root / ".." / "outside.json", root=root)

            # Direct symlink rejected
            link_file = root / "link.json"
            os.symlink(outside, link_file)
            with self.assertRaises(ssot_common.SSOTError):
                ssot_common.read_json_safe(link_file, root=root)
            with self.assertRaises(ssot_common.SSOTError):
                ssot_common.atomic_write_text(link_file, "hello", root=root)

            # Symlink parent directory rejected when bounded by root
            outside_dir = Path(tmpdir) / "outside_dir"
            outside_dir.mkdir()
            (outside_dir / "ext.json").write_text('{"schema_version": 1}', encoding="utf-8")
            link_dir = root / "link_dir"
            os.symlink(outside_dir, link_dir)
            with self.assertRaises(ssot_common.SSOTError):
                ssot_common.atomic_write_text(link_dir / "out.md", "hello", root=root)
            with self.assertRaises(ssot_common.SSOTError):
                ssot_common.reject_symlink_path(link_dir / "ext.json", root=root)

            # Unbounded external path allows symlinked ancestor (e.g. /var -> /private/var) if target is regular,
            # while still rejecting a symlink target itself
            loaded = ssot_common.read_json_safe(link_dir / "ext.json", root=None)
            self.assertEqual(loaded["schema_version"], 1)
            with self.assertRaises(ssot_common.SSOTError):
                ssot_common.read_json_safe(link_file, root=None)

    def test_atomic_write_failure_rollback_preserves_original(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            target = root / "PORTING-MATRIX.md"
            original = "ORIGINAL CONTENT\n"
            target.write_text(original, encoding="utf-8")

            def _boom(_tmp: Path) -> None:
                raise OSError("simulated disk error before replace")

            with self.assertRaises(OSError):
                ssot_common.atomic_write_text(target, "CORRUPTED NEW CONTENT\n", root=root, before_replace_hook=_boom)

            self.assertEqual(target.read_text(encoding="utf-8"), original)
            leftovers = [p.name for p in root.iterdir() if p.name.endswith(".tmp")]
            self.assertEqual(leftovers, [])

    def test_matrix_drift_detection(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            work = Path(tmpdir) / "devices_copy"
            shutil.copytree(REPO_ROOT / "catalog", work / "catalog")
            shutil.copytree(REPO_ROOT / "devices", work / "devices")

            # Generate fresh matrices -> check passes
            self.assertEqual(
                render_porting_matrix.check_or_write_matrices(work / "catalog" / "devices.json", work, check=False, root=work),
                [],
            )
            self.assertEqual(validate_registry.validate_all(work, check_matrix=True), 0)

            # Introduce drift -> check fails
            (work / "PORTING-MATRIX.md").write_text("# drifted\n", encoding="utf-8")
            drift = render_porting_matrix.check_or_write_matrices(work / "catalog" / "devices.json", work, check=True, root=work)
            self.assertEqual(drift, ["matrix_drift:PORTING-MATRIX.md"])
            self.assertEqual(validate_registry.validate_all(work, check_matrix=True), 1)


if __name__ == "__main__":
    unittest.main()
