#!/usr/bin/env python3
"""Validate and merge official .bilp plugin catalog entries (schemaVersion = 1)."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import pathlib
import re
import sys
import urllib.parse

CURRENT_SCHEMA_VERSION = 1
DEFAULT_REPOSITORY = "jichuo1/Bilibili_Innocent_Lab_Plugins"
MAX_CATALOG_BYTES = 512 * 1024
MAX_V2_PACKAGE_BYTES = 160 * 1024 * 1024

ID_RE = re.compile(r"^[a-z0-9][a-z0-9._-]{2,63}$")
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
FILE_NAME_RE = re.compile(r"^[a-zA-Z0-9._-]+\.bilp$")
SUPPORTED_ABIS = {"arm64-v8a", "armeabi-v7a"}
OPTIONAL_LOCALIZED_KEYS = (
    "displayNameZh",
    "displayNameZhHant",
    "summaryZh",
    "summaryZhHant",
)


def _require(cond: bool, msg: str) -> None:
    if not cond:
        raise ValueError(msg)


def _is_int(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def validate_official_download_url(raw_url: str, expected_repository: str) -> None:
    text = raw_url.strip()
    parsed = urllib.parse.urlparse(text)
    _require(parsed.scheme.lower() == "https", f"Download URL must use https: {text}")
    _require(parsed.username is None and parsed.password is None, f"URL must not contain userinfo: {text}")
    _require((parsed.hostname or "").lower() == "github.com", f"URL host must be github.com: {text}")
    _require(parsed.port in (None, 443), f"URL port must be default 443: {text}")
    _require(not parsed.fragment, f"URL must not contain fragment: {text}")
    path = parsed.path
    prefix = f"/{expected_repository}/releases/download/"
    _require(
        path.startswith(prefix) and ".." not in path and "\\" not in path,
        f"URL path does not match {prefix}<tag>/<file>.bilp: {text}",
    )
    tail = path[len(prefix) :]
    slash = tail.find("/")
    _require(0 < slash < len(tail) - 1, f"Missing release tag or filename in URL: {text}")
    file_name = tail[slash + 1 :]
    _require("/" not in file_name and file_name.endswith(".bilp"), f"Invalid asset filename in URL: {text}")


def validate_entry(entry: object, expected_repository: str) -> str:
    _require(isinstance(entry, dict), "Catalog plugin entry must be an object")
    assert isinstance(entry, dict)

    pid = str(entry.get("pluginId", "")).strip()
    _require(bool(ID_RE.match(pid)) and ".." not in pid, f"Invalid pluginId: {pid!r}")

    display_name = str(entry.get("displayName", "")).strip()
    _require(bool(display_name), f"Missing displayName for {pid}")

    version_code = entry.get("versionCode")
    _require(_is_int(version_code) and int(version_code) > 0, f"Invalid versionCode for {pid}: {version_code!r}")

    version_name = str(entry.get("versionName", "")).strip()
    _require(bool(version_name), f"Missing versionName for {pid}")

    min_host = entry.get("minHostVersionCode", 1)
    _require(_is_int(min_host) and int(min_host) > 0, f"Invalid minHostVersionCode for {pid}")
    max_host = entry.get("maxHostVersionCode")
    if max_host is not None:
        _require(_is_int(max_host) and int(max_host) >= int(min_host), f"Invalid maxHostVersionCode for {pid}")

    min_api = entry.get("minApiLevel", 1)
    _require(_is_int(min_api) and int(min_api) >= 1, f"Invalid minApiLevel for {pid}")
    max_api = entry.get("maxApiLevel")
    if max_api is not None:
        _require(_is_int(max_api) and int(max_api) >= int(min_api), f"Invalid maxApiLevel for {pid}")

    abis = entry.get("supportedAbis", [])
    _require(isinstance(abis, list) and all(isinstance(a, str) and a in SUPPORTED_ABIS for a in abis), f"Unsupported ABI in {pid}")

    file_name = str(entry.get("fileName", "")).strip()
    _require(bool(FILE_NAME_RE.match(file_name)) and ".." not in file_name, f"Invalid fileName for {pid}: {file_name!r}")

    size_bytes = entry.get("sizeBytes")
    _require(
        _is_int(size_bytes) and 1 <= int(size_bytes) <= MAX_V2_PACKAGE_BYTES,
        f"Out-of-range sizeBytes for {pid}: {size_bytes!r}",
    )

    sha256 = str(entry.get("sha256", "")).strip().lower()
    _require(bool(SHA256_RE.match(sha256)), f"Invalid sha256 for {pid}: {sha256!r}")

    release_tag = str(entry.get("releaseTag", "")).strip()
    _require(
        bool(release_tag) and ".." not in release_tag and "/" not in release_tag and "\\" not in release_tag,
        f"Invalid releaseTag for {pid}: {release_tag!r}",
    )

    urls = entry.get("downloadUrls")
    _require(isinstance(urls, list) and len(urls) > 0, f"Missing downloadUrls for {pid}")
    for url in urls:
        _require(isinstance(url, str), f"Non-string downloadUrl for {pid}")
        validate_official_download_url(str(url), expected_repository)

    return pid


def validate_catalog_dict(data: object, expected_repository: str) -> dict:
    _require(isinstance(data, dict), "Catalog root must be a JSON object")
    assert isinstance(data, dict)

    schema_version = data.get("schemaVersion")
    _require(schema_version == CURRENT_SCHEMA_VERSION and not isinstance(schema_version, bool), f"Unsupported schemaVersion: {schema_version!r}")

    repository = str(data.get("repository", "")).strip()
    _require(repository == expected_repository, f"Unexpected repository: {repository!r} != {expected_repository!r}")

    plugins = data.get("plugins")
    _require(isinstance(plugins, list), "Catalog 'plugins' must be a list")
    assert isinstance(plugins, list)

    seen_ids: set[str] = set()
    for entry in plugins:
        pid = validate_entry(entry, expected_repository)
        _require(pid not in seen_ids, f"Duplicate pluginId in catalog: {pid}")
        seen_ids.add(pid)

    raw_bytes = json.dumps(data, ensure_ascii=False).encode("utf-8")
    _require(len(raw_bytes) <= MAX_CATALOG_BYTES, f"Catalog exceeds max byte budget ({len(raw_bytes)} > {MAX_CATALOG_BYTES})")
    return data


def load_json_checked(path: pathlib.Path, expected_repository: str) -> dict:
    raw = path.read_bytes()
    _require(len(raw) <= MAX_CATALOG_BYTES, f"{path} exceeds {MAX_CATALOG_BYTES} bytes")
    data = json.loads(raw.decode("utf-8"))
    return validate_catalog_dict(data, expected_repository)


def merge_catalog(catalog_path: pathlib.Path, entries_path: pathlib.Path, expected_repository: str) -> dict:
    existing = (
        load_json_checked(catalog_path, expected_repository)
        if catalog_path.is_file()
        else {
            "schemaVersion": CURRENT_SCHEMA_VERSION,
            "generatedAt": "",
            "repository": expected_repository,
            "plugins": [],
        }
    )
    incoming = load_json_checked(entries_path, expected_repository)

    merged_by_id: dict[str, dict] = {}
    order: list[str] = []
    for item in existing["plugins"]:
        pid = item["pluginId"]
        merged_by_id[pid] = item
        order.append(pid)

    for item in incoming["plugins"]:
        pid = item["pluginId"]
        if pid not in merged_by_id:
            order.append(pid)
        merged_by_id[pid] = item

    now_iso = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    out = {
        "schemaVersion": CURRENT_SCHEMA_VERSION,
        "generatedAt": incoming.get("generatedAt") or now_iso,
        "repository": expected_repository,
        "plugins": [merged_by_id[pid] for pid in order],
    }
    validate_catalog_dict(out, expected_repository)
    encoded = json.dumps(out, ensure_ascii=False, indent=2) + "\n"
    _require(len(encoded.encode("utf-8")) <= MAX_CATALOG_BYTES, "Merged catalog exceeds 512 KiB budget")
    catalog_path.write_text(encoded, encoding="utf-8")
    return out


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Validate or merge Bilibili Innocent Lab plugin catalog.json")
    parser.add_argument("--repository", default=DEFAULT_REPOSITORY, help="Expected <owner>/<repo>")
    parser.add_argument("--validate", type=pathlib.Path, help="Path to catalog JSON file to validate")
    parser.add_argument("--merge", type=pathlib.Path, help="Path to catalog-entries.json to merge into --catalog")
    parser.add_argument("--catalog", type=pathlib.Path, default=pathlib.Path("catalog.json"), help="Target catalog.json path for --merge")
    args = parser.parse_args(argv)

    if not args.validate and not args.merge:
        parser.error("Specify --validate <path> or --merge <entries.json>")

    try:
        if args.merge:
            merged = merge_catalog(args.catalog, args.merge, args.repository)
            print(f"Merged catalog entries into {args.catalog} ({len(merged['plugins'])} plugin(s))")
        if args.validate:
            validated = load_json_checked(args.validate, args.repository)
            print(f"Validated {args.validate}: OK ({len(validated['plugins'])} plugin(s))")
    except Exception as exc:
        print(f"Catalog validation/merge failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
