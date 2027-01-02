#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: Apache-2.0
"""Shared SSOT safety, symlink, atomic-write, and catalog-validation helpers."""

from __future__ import annotations

import json
import os
import re
import tempfile
from pathlib import Path
from typing import Any, Callable
from urllib.parse import unquote, urlsplit

MIDDLE_DOTS = ("\u00b7", "\u30fb")
_REPO_SLUG_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*/[A-Za-z0-9][A-Za-z0-9._-]*$")
_SOC_ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
_DEVICE_ID_RE = re.compile(r"^[a-z0-9-]+/[a-z0-9][a-z0-9._-]*$")
_REF_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._/-]{0,127}$")
_HOST_RE = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?(?:\.[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?)+$")
_CTRL_RE = re.compile(r"[\x00-\x1f\x7f]")
_CTRL_OR_WS_RE = re.compile(r"[\s\x00-\x1f\x7f]")
_ALLOWED_FORM_FACTORS = frozenset({"phone", "tablet", "laptop", "desktop", "sbc", "tv"})
_ALLOWED_STATUS_TIERS = frozenset({"stage4", "stage3", "stage1-2", "incubating"})
_ALLOWED_STAGE_CODES = frozenset({"stage-4", "stage-3", "stage-2", "stage-1-2", "stage-1", "stage-0", "incubating"})
_ALLOWED_VISIBILITY = frozenset({"public", "private"})
_PRIVATE_REPO_SUFFIXES = ("-firmware", "-overlay", "-private", "-dev")
_PRIVATE_REPO_NAMES = frozenset({"qualcomm-common"})


class SSOTError(ValueError):
    """Raised on path safety, symlink, JSON, or atomic I/O violations."""


def contains_middle_dot(text: str) -> bool:
    return any(ch in text for ch in MIDDLE_DOTS)


def _relative_to_root(root: Path, candidate: Path) -> tuple[Path, Path]:
    if "\x00" in str(candidate):
        raise SSOTError(f"NUL byte forbidden in path: {candidate!r}")
    root_lex = Path(os.path.abspath(str(root)))
    root_abs = root.resolve(strict=False)
    if candidate.is_absolute():
        raw_abs = Path(os.path.normpath(os.path.abspath(str(candidate))))
        for base in (root_abs, root_lex):
            try:
                return root_abs, raw_abs.relative_to(base)
            except ValueError:
                continue
        raise SSOTError(f"Path escapes workspace root: {candidate}")
    raw_abs = Path(os.path.normpath(str(root_abs / candidate)))
    try:
        return root_abs, raw_abs.relative_to(root_abs)
    except ValueError as exc:
        raise SSOTError(f"Path escapes workspace root: {candidate}") from exc


def ensure_safe_path(root: Path, candidate: Path, *, allow_root: bool = False) -> Path:
    """Resolve candidate within root while rejecting '..' escapes and any symlink hop."""
    root_abs, rel = _relative_to_root(root, candidate)

    if rel == Path("."):
        if not allow_root:
            raise SSOTError("Workspace root itself is not a valid file target")
        return root_abs

    cur = root_abs
    for part in rel.parts:
        if part in ("", ".", ".."):
            raise SSOTError(f"Unsafe path component in {candidate}")
        cur = cur / part
        if cur.is_symlink():
            raise SSOTError(f"Symlink component rejected: {cur}")

    resolved = cur.resolve(strict=False)
    try:
        resolved.relative_to(root_abs)
    except ValueError as exc:
        raise SSOTError(f"Resolved path escapes root: {candidate}") from exc
    return cur


def reject_symlink_path(path: Path, *, root: Path | None = None) -> Path:
    """Reject symlink target (or all in-root symlink segments when root is bounded)."""
    if "\x00" in str(path):
        raise SSOTError(f"NUL byte forbidden in path: {path!r}")
    if root is not None:
        return ensure_safe_path(root, path)
    raw = Path(os.path.abspath(str(path)))
    if raw.is_symlink():
        raise SSOTError(f"Symlink target rejected in path: {raw}")
    return raw


def read_json_safe(path: Path, *, root: Path | None = None) -> dict[str, Any]:
    """Read a UTF-8 JSON object safely while refusing symlinks and root escapes."""
    safe_path = ensure_safe_path(root, path) if root is not None else reject_symlink_path(path)
    if not safe_path.is_file():
        raise SSOTError(f"JSON file not found: {safe_path}")
    try:
        raw = safe_path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise SSOTError(f"Failed to read UTF-8 JSON {safe_path}: {exc}") from exc
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise SSOTError(f"Malformed JSON in {safe_path}: {exc}") from exc
    if not isinstance(data, dict):
        raise SSOTError(f"Expected top-level JSON object in {safe_path}")
    return data


def atomic_write_text(
    path: Path,
    content: str,
    *,
    root: Path | None = None,
    before_replace_hook: Callable[[Path], None] | None = None,
) -> None:
    """Atomically write UTF-8 text via sibling temp file and roll back cleanly on failure."""
    safe_path = ensure_safe_path(root, path) if root is not None else reject_symlink_path(path)
    parent = safe_path.parent
    parent.mkdir(parents=True, exist_ok=True)
    tmp_path: Path | None = None
    try:
        fd, tmp_name = tempfile.mkstemp(prefix=f".{safe_path.name}.", suffix=".tmp", dir=str(parent))
        tmp_path = Path(tmp_name)
        try:
            with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(content)
                handle.flush()
                os.fsync(handle.fileno())
        except Exception:
            if tmp_path.exists():
                tmp_path.unlink()
            raise
        if before_replace_hook is not None:
            before_replace_hook(tmp_path)
        os.replace(tmp_path, safe_path)
        tmp_path = None
    finally:
        if tmp_path is not None and tmp_path.exists():
            tmp_path.unlink()


def _is_private_repo_segment(segment: str) -> bool:
    clean = segment.strip().lower()
    while clean.endswith(".git"):
        clean = clean[:-4]
    if not clean:
        return False
    return clean in _PRIVATE_REPO_NAMES or clean.endswith(_PRIVATE_REPO_SUFFIXES)


def _url_references_private_repo(parsed_path: str) -> bool:
    norm_path = parsed_path.lower().rstrip("/")
    if norm_path.endswith(".git"):
        norm_path = norm_path[:-4]
    segments = [seg for seg in norm_path.split("/") if seg]
    return any(_is_private_repo_segment(seg) for seg in segments)


def validate_external_upstream(obj: Any, context: str) -> list[str]:
    """Validate optional federated external_upstream object."""
    errors: list[str] = []
    if not isinstance(obj, dict):
        return [f"{context}.external_upstream must be an object"]
    allowed_keys = {"org", "repo", "url", "ref", "notes"}
    extra = sorted(set(obj.keys()) - allowed_keys)
    if extra:
        errors.append(f"{context}.external_upstream has unexpected keys: {extra}")

    for key in ("org", "repo"):
        val = obj.get(key)
        if (
            not isinstance(val, str)
            or not val.strip()
            or _CTRL_OR_WS_RE.search(val)
            or contains_middle_dot(val)
            or "/" in val
            or "\\" in val
            or ".." in val
        ):
            errors.append(f"{context}.external_upstream.{key} must be a clean non-empty token")
        elif key == "repo" and _is_private_repo_segment(val):
            errors.append(f"{context}.external_upstream.{key} references private/firmware repository")

    url = obj.get("url")
    if (
        not isinstance(url, str)
        or not url
        or _CTRL_OR_WS_RE.search(url)
        or contains_middle_dot(url)
        or "\\" in url
        or "?" in url
        or "#" in url
    ):
        errors.append(f"{context}.external_upstream.url must be a clean https:// URL string")
    else:
        parsed = urlsplit(url)
        decoded_path = unquote(parsed.path)
        if parsed.scheme != "https" or not parsed.hostname or not _HOST_RE.match(parsed.hostname):
            errors.append(f"{context}.external_upstream.url must use https:// with a valid host")
        if parsed.username or parsed.password or parsed.query or parsed.fragment:
            errors.append(f"{context}.external_upstream.url must not embed credentials, query, or fragment")
        if (
            not decoded_path
            or decoded_path.rstrip("/") == ""
            or ".." in parsed.path.split("/")
            or ".." in decoded_path.split("/")
        ):
            errors.append(f"{context}.external_upstream.url path is invalid")
        if _url_references_private_repo(decoded_path):
            errors.append(f"{context}.external_upstream.url must not reference private/firmware repos")

    if "ref" in obj:
        ref = obj["ref"]
        if (
            not isinstance(ref, str)
            or not _REF_RE.match(ref)
            or contains_middle_dot(ref)
            or ".." in ref
            or "//" in ref
            or "@{" in ref
            or ref.endswith(("/", ".", ".lock"))
        ):
            errors.append(f"{context}.external_upstream.ref is invalid: {ref!r}")
    if "notes" in obj:
        notes = obj["notes"]
        if not isinstance(notes, str) or _CTRL_RE.search(notes) or contains_middle_dot(notes):
            errors.append(f"{context}.external_upstream.notes must be a clean string without control chars or middle dots")
    return errors


def _validate_text_fields(obj: dict[str, Any], fields: tuple[str, ...], ctx: str, errors: list[str]) -> None:
    for field in fields:
        val = obj.get(field)
        if not isinstance(val, str) or not val.strip():
            errors.append(f"{ctx}: missing non-empty string field {field}")
        elif contains_middle_dot(val):
            errors.append(f"{ctx}: forbidden middle dot in field {field}")


def _validate_socs(socs: Any, errors: list[str]) -> set[str]:
    soc_ids: set[str] = set()
    if not isinstance(socs, list) or not socs:
        errors.append("catalog.socs must be a non-empty list")
        return soc_ids
    for idx, soc in enumerate(socs):
        ctx = f"socs[{idx}]"
        if not isinstance(soc, dict):
            errors.append(f"{ctx}: must be an object")
            continue
        sid = soc.get("id")
        if not isinstance(sid, str) or not _SOC_ID_RE.match(sid):
            errors.append(f"{ctx}: invalid soc id {sid!r}")
            continue
        if sid in soc_ids:
            errors.append(f"{ctx}: duplicate soc id {sid!r}")
        soc_ids.add(sid)
        _validate_text_fields(
            soc,
            ("vendor", "label", "name", "name_zh", "family", "ws_family", "ohos_soc_name", "team"),
            ctx,
            errors,
        )
        for rk in ("bsp_repo", "kernel_repo"):
            if not isinstance(soc.get(rk), str) or not _REPO_SLUG_RE.match(soc[rk]):
                errors.append(f"{ctx}: invalid {rk} {soc.get(rk)!r}")
        for vk in ("bsp_visibility", "kernel_visibility"):
            if soc.get(vk) not in _ALLOWED_VISIBILITY:
                errors.append(f"{ctx}: invalid {vk} {soc.get(vk)!r}")
        if "common_repo" in soc and (not isinstance(soc["common_repo"], str) or not _REPO_SLUG_RE.match(soc["common_repo"])):
            errors.append(f"{ctx}: invalid common_repo {soc.get('common_repo')!r}")
        if "external_upstream" in soc:
            errors.extend(validate_external_upstream(soc["external_upstream"], ctx))
    return soc_ids


def _validate_devices(devices: Any, soc_ids: set[str], errors: list[str]) -> None:
    if not isinstance(devices, list) or not devices:
        errors.append("catalog.devices must be a non-empty list")
        return
    seen_ids: set[str] = set()
    for idx, dev in enumerate(devices):
        ctx = f"devices[{idx}]"
        if not isinstance(dev, dict):
            errors.append(f"{ctx}: must be an object")
            continue
        did = dev.get("id")
        if not isinstance(did, str) or not _DEVICE_ID_RE.match(did):
            errors.append(f"{ctx}: invalid device id {did!r}")
            continue
        if did in seen_ids:
            errors.append(f"{ctx}: duplicate device id {did!r}")
        seen_ids.add(did)
        if did != f"{dev.get('vendor')}/{dev.get('codename')}":
            errors.append(f"{ctx}: id {did!r} does not match vendor/codename")
        if dev.get("soc") not in soc_ids:
            errors.append(f"{ctx}: unknown soc foreign key {dev.get('soc')!r}")
        if dev.get("form_factor") not in _ALLOWED_FORM_FACTORS:
            errors.append(f"{ctx}: invalid form_factor {dev.get('form_factor')!r}")
        if dev.get("status_tier") not in _ALLOWED_STATUS_TIERS:
            errors.append(f"{ctx}: invalid status_tier {dev.get('status_tier')!r}")
        if dev.get("stage_code") not in _ALLOWED_STAGE_CODES:
            errors.append(f"{ctx}: invalid stage_code {dev.get('stage_code')!r}")
        if not isinstance(dev.get("maintained"), bool):
            errors.append(f"{ctx}: maintained must be boolean")
        _validate_text_fields(
            dev,
            (
                "vendor", "codename", "model", "model_zh", "soc_label",
                "stage", "stage_zh", "stage_short", "stage_short_zh",
                "team", "notes", "notes_zh",
            ),
            ctx,
            errors,
        )
        maint = dev.get("maintainers")
        if not isinstance(maint, list) or not maint or not all(isinstance(m, str) and m.strip() for m in maint):
            errors.append(f"{ctx}: maintainers must be a non-empty list of strings")
        for rk in ("bsp_repo", "kernel_repo", "overlay_repo", "firmware_repo"):
            if not isinstance(dev.get(rk), str) or not _REPO_SLUG_RE.match(dev[rk]):
                errors.append(f"{ctx}: invalid {rk} {dev.get(rk)!r}")
        for vk in ("bsp_visibility", "kernel_visibility", "overlay_visibility"):
            if dev.get(vk) not in _ALLOWED_VISIBILITY:
                errors.append(f"{ctx}: invalid {vk} {dev.get(vk)!r}")
        if dev.get("firmware_visibility") != "permanent-private":
            errors.append(f"{ctx}: firmware_visibility must be 'permanent-private'")
        if "common_repo" in dev and (not isinstance(dev["common_repo"], str) or not _REPO_SLUG_RE.match(dev["common_repo"])):
            errors.append(f"{ctx}: invalid common_repo {dev.get('common_repo')!r}")
        if "external_upstream" in dev:
            errors.extend(validate_external_upstream(dev["external_upstream"], ctx))


def validate_catalog_data(data: dict[str, Any]) -> list[str]:
    """Validate complete catalog/devices.json invariants and return list of errors."""
    errors: list[str] = []
    if data.get("schema_version") != 1:
        errors.append(f"catalog.schema_version must be 1 (got {data.get('schema_version')!r})")
    if not isinstance(data.get("ecosystem"), dict):
        errors.append("catalog.ecosystem must be an object")
    soc_ids = _validate_socs(data.get("socs"), errors)
    _validate_devices(data.get("devices"), soc_ids, errors)

    candidates = data.get("candidates")
    if not isinstance(candidates, list):
        errors.append("catalog.candidates must be a list")
    else:
        seen_cand: set[str] = set()
        for idx, cand in enumerate(candidates):
            ctx = f"candidates[{idx}]"
            if not isinstance(cand, dict):
                errors.append(f"{ctx}: must be an object")
                continue
            code = cand.get("codename")
            if not isinstance(code, str) or not code:
                errors.append(f"{ctx}: missing codename")
            elif code in seen_cand:
                errors.append(f"{ctx}: duplicate candidate codename {code!r}")
            else:
                seen_cand.add(code)
            _validate_text_fields(cand, ("model", "model_zh", "soc_label", "status", "status_zh"), ctx, errors)

    pools = data.get("shared_pools")
    if not isinstance(pools, list):
        errors.append("catalog.shared_pools must be a list")
    else:
        seen_pools: set[str] = set()
        for idx, pool in enumerate(pools):
            ctx = f"shared_pools[{idx}]"
            if not isinstance(pool, dict):
                errors.append(f"{ctx}: must be an object")
                continue
            pid = pool.get("id")
            if not isinstance(pid, str) or not pid or pid in seen_pools:
                errors.append(f"{ctx}: invalid or duplicate pool id {pid!r}")
            else:
                seen_pools.add(pid)
            if pool.get("visibility") not in _ALLOWED_VISIBILITY:
                errors.append(f"{ctx}: invalid visibility {pool.get('visibility')!r}")
            if not isinstance(pool.get("repo"), str) or not _REPO_SLUG_RE.match(pool["repo"]):
                errors.append(f"{ctx}: invalid repo {pool.get('repo')!r}")
            _validate_text_fields(pool, ("license", "status", "status_zh", "scope", "scope_zh"), ctx, errors)
    return errors
