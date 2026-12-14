#!/usr/bin/env python3
"""Deterministically synchronize README.md plugin tables and checksums from catalog.json."""

from __future__ import annotations

import argparse
import json
import pathlib
import sys
import urllib.parse

DEFAULT_REPOSITORY = "jichuo1/Bilibili_Innocent_Lab_Plugins"
DEFAULT_STANDARDS_REPO = "jichuo1/Bilibili_Innocent_Lab_Plugin_Standard"
MAIN_REPOSITORY = "jichuo1/Bilibili_Innocent_Lab"

BEGIN_BADGES = "<!-- BEGIN:AUTO_HEADER_BADGES -->"
END_BADGES = "<!-- END:AUTO_HEADER_BADGES -->"
BEGIN_SUMMARY = "<!-- BEGIN:AUTO_PLUGINS_SUMMARY -->"
END_SUMMARY = "<!-- END:AUTO_PLUGINS_SUMMARY -->"
BEGIN_TABLE = "<!-- BEGIN:AUTO_PLUGINS_TABLE -->"
END_TABLE = "<!-- END:AUTO_PLUGINS_TABLE -->"
BEGIN_CHECKSUMS = "<!-- BEGIN:AUTO_CHECKSUMS -->"
END_CHECKSUMS = "<!-- END:AUTO_CHECKSUMS -->"


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def escape_md_cell(value: object) -> str:
    """Escape pipes and collapse newlines/whitespace so GFM table cells stay intact."""
    text = " ".join(str(value or "").replace("\r", " ").replace("\n", " ").split())
    return text.replace("|", "\\|")


def format_size(size_bytes: int) -> str:
    """Format byte size cleanly into MiB, KiB, or B."""
    if size_bytes >= 1024 * 1024:
        return f"{size_bytes / (1024 * 1024):.2f} MiB"
    if size_bytes >= 1024:
        return f"{size_bytes / 1024:.2f} KiB"
    return f"{size_bytes} B"


def format_abis(supported_abis: list[str]) -> str:
    if not supported_abis:
        return "`纯 DEX（全架构）`"
    return "<br>".join(f"`{escape_md_cell(abi)}`" for abi in supported_abis)


def format_api_range(entry: dict) -> str:
    min_api = entry.get("minApiLevel", 1)
    max_api = entry.get("maxApiLevel")
    if max_api is None:
        return f"API {min_api}+"
    if min_api == max_api:
        return f"API {min_api}"
    return f"API {min_api}..{max_api}"


def _shields_escape(value: str) -> str:
    return value.replace("-", "--").replace("_", "__")


def _badge_abi_label(plugins: list[dict]) -> str:
    abis: list[str] = []
    has_pure_dex = False
    for entry in plugins:
        entry_abis = entry.get("supportedAbis") or []
        if not entry_abis:
            has_pure_dex = True
        for abi in entry_abis:
            if abi not in abis:
                abis.append(abi)
    parts = [_shields_escape(abi) for abi in abis]
    if has_pure_dex:
        parts.append("Pure DEX")
    if not parts:
        parts = [_shields_escape("arm64-v8a"), _shields_escape("armeabi-v7a")]
    return urllib.parse.quote(" | ".join(parts), safe="")


def render_header_badges(catalog: dict, repository: str, standards_repo: str) -> str:
    plugins = catalog["plugins"]
    count = len(plugins)
    abi_encoded = _badge_abi_label(plugins)
    repo_url = f"https://github.com/{repository}"
    standards_url = f"https://github.com/{standards_repo}"
    main_url = f"https://github.com/{MAIN_REPOSITORY}"
    lines = [
        f"[![插件收录](https://img.shields.io/badge/%E5%AE%98%E6%96%B9%E6%8F%92%E4%BB%B6-{count}%20%E4%B8%AA-00AEEC?style=flat-square&labelColor=2d3a55)](#官方插件)",
        f"[![插件格式](https://img.shields.io/badge/%E6%A0%BC%E5%BC%8F-.bilp%20v2-FB7299?style=flat-square&labelColor=2d3a55)]({standards_url}/blob/main/docs/bilp-format.md)",
        f"[![支持架构](https://img.shields.io/badge/ABI-{abi_encoded}-2d3a55?style=flat-square&labelColor=2d3a55)](#官方插件)",
        f"[![主项目](https://img.shields.io/badge/%E4%B8%BB%E9%A1%B9%E7%9B%AE-Bilibili%20Innocent%20Lab-00AEEC?style=flat-square&logo=github&labelColor=2d3a55)]({main_url})",
        f"[![开发标准](https://img.shields.io/badge/%E5%BC%80%E5%8F%91%E6%A0%87%E5%87%86-Plugin%20Standard-FB7299?style=flat-square&logo=github&labelColor=2d3a55)]({standards_url})",
        f"[![Releases](https://img.shields.io/badge/GitHub-Releases-2d3a55?style=flat-square&logo=github&labelColor=2d3a55)]({repo_url}/releases)",
        f"[![交流群](https://img.shields.io/badge/Telegram-%E4%BA%A4%E6%B5%81%E7%BE%A4-26A5E4?style=flat-square&logo=telegram&labelColor=2d3a55)](https://t.me/Bilibili_Innocent_Lab)",
    ]
    return "\n".join(lines)


def render_plugins_summary(catalog: dict, repository: str) -> str:
    plugins = catalog["plugins"]
    generated_at = str(catalog.get("generatedAt") or "").strip()
    ts_part = f"目录最近同步：`{escape_md_cell(generated_at)}` · " if generated_at else ""
    releases_url = f"https://github.com/{repository}/releases"
    return (
        f"{ts_part}当前共收录 **{len(plugins)}** 个官方签名 `.bilp` 插件"
        f"（各插件采用独立 Release Tag 发布，完整版本归档见 [Releases 页面]({releases_url})）。"
    )


def render_plugins_table(catalog: dict) -> str:
    plugins = catalog["plugins"]
    if not plugins:
        return "_当前目录暂无可用官方插件。_"

    lines = [
        "| 插件名称 | 功能说明 | 支持架构 | 当前版本 | 体积 | 下载链接 |",
        "| --- | --- | :---: | :---: | :---: | :---: |",
    ]
    for entry in plugins:
        pid = escape_md_cell(entry["pluginId"])
        display_name = escape_md_cell(entry.get("displayNameZh") or entry["displayName"])
        summary = escape_md_cell(entry.get("summaryZh") or entry.get("summary") or "")
        abis = format_abis(entry.get("supportedAbis") or [])
        version_name = escape_md_cell(entry["versionName"])
        api_range = escape_md_cell(format_api_range(entry))
        version_cell = f"`v{version_name}`<br><sub>{api_range}</sub>"
        size_cell = f"`{format_size(int(entry['sizeBytes']))}`"
        urls = entry.get("downloadUrls") or []
        _require(bool(urls), f"Plugin {pid} missing downloadUrls")
        download_url = str(urls[0]).strip().replace(" ", "%20")
        lines.append(
            f"| **{display_name}**<br>`{pid}` | {summary} | {abis} | {version_cell} | {size_cell} | [下载 `.bilp`]({download_url}) |"
        )
    return "\n".join(lines)


def render_checksums_section(catalog: dict, repository: str) -> str:
    plugins = catalog["plugins"]
    lines = [
        "<details>",
        "<summary><b>展开各官方插件当前版本文件校验值（SHA-256）</b></summary>",
        "",
        "<br>",
        "",
        "| 插件 ID | 包文件名 | Release Tag | 字节大小 | `SHA-256` |",
        "| --- | --- | :---: | :---: | --- |",
    ]
    for entry in plugins:
        pid = escape_md_cell(entry["pluginId"])
        file_name = escape_md_cell(entry["fileName"])
        tag = str(entry["releaseTag"]).strip()
        tag_esc = escape_md_cell(tag)
        tag_url = f"https://github.com/{repository}/releases/tag/{urllib.parse.quote(tag, safe='')}"
        sums_url = f"https://github.com/{repository}/releases/download/{urllib.parse.quote(tag, safe='')}/SHA256SUMS.txt"
        size_bytes = int(entry["sizeBytes"])
        sha256 = escape_md_cell(str(entry["sha256"]).strip().lower())
        lines.append(
            f"| `{pid}` | `{file_name}` | [`{tag_esc}`]({tag_url}) ([校验清单]({sums_url})) | `{size_bytes}` | `{sha256}` |"
        )
    lines.extend(["", "</details>"])
    return "\n".join(lines)


def replace_bounded_section(text: str, begin_marker: str, end_marker: str, body: str) -> str:
    begin_count = text.count(begin_marker)
    end_count = text.count(end_marker)
    _require(begin_count == 1, f"Expected exactly 1 occurrence of '{begin_marker}', found {begin_count}")
    _require(end_count == 1, f"Expected exactly 1 occurrence of '{end_marker}', found {end_count}")

    begin_idx = text.index(begin_marker)
    end_idx = text.index(end_marker)
    _require(begin_idx < end_idx, f"Marker '{begin_marker}' must appear before '{end_marker}'")

    after_begin = begin_idx + len(begin_marker)
    return f"{text[:after_begin]}\n{body}\n{text[end_idx:]}"


def validate_catalog_shape(data: object, expected_repository: str) -> dict:
    _require(isinstance(data, dict), "catalog.json root must be a JSON object")
    assert isinstance(data, dict)
    _require(
        data.get("schemaVersion") == 1 and not isinstance(data.get("schemaVersion"), bool),
        f"Unsupported schemaVersion: {data.get('schemaVersion')!r}",
    )
    repo = str(data.get("repository", "")).strip()
    _require(repo == expected_repository, f"Catalog repository {repo!r} != expected {expected_repository!r}")
    plugins = data.get("plugins")
    _require(isinstance(plugins, list), "catalog.json 'plugins' must be a list")
    assert isinstance(plugins, list)
    seen_ids: set[str] = set()
    for entry in plugins:
        _require(isinstance(entry, dict), "Each catalog plugin entry must be a JSON object")
        pid = str(entry.get("pluginId", "")).strip()
        _require(bool(pid), "Plugin entry missing pluginId")
        _require(pid not in seen_ids, f"Duplicate pluginId in catalog: {pid}")
        seen_ids.add(pid)
        for key in ("displayName", "versionName", "fileName", "sha256", "releaseTag"):
            _require(bool(str(entry.get(key, "")).strip()), f"Plugin {pid} missing '{key}'")
        size_bytes = entry.get("sizeBytes")
        _require(isinstance(size_bytes, int) and not isinstance(size_bytes, bool) and size_bytes > 0, f"Invalid sizeBytes for {pid}")
        urls = entry.get("downloadUrls")
        _require(isinstance(urls, list) and len(urls) > 0, f"Plugin {pid} missing downloadUrls")
    return data


def render_readme(
    catalog: dict,
    readme_text: str,
    repository: str,
    standards_repo: str,
) -> str:
    normalized = readme_text.replace("\r\n", "\n").replace("\r", "\n")
    updated = replace_bounded_section(
        normalized,
        BEGIN_BADGES,
        END_BADGES,
        render_header_badges(catalog, repository, standards_repo),
    )
    updated = replace_bounded_section(
        updated,
        BEGIN_SUMMARY,
        END_SUMMARY,
        render_plugins_summary(catalog, repository),
    )
    updated = replace_bounded_section(
        updated,
        BEGIN_TABLE,
        END_TABLE,
        render_plugins_table(catalog),
    )
    updated = replace_bounded_section(
        updated,
        BEGIN_CHECKSUMS,
        END_CHECKSUMS,
        render_checksums_section(catalog, repository),
    )
    return updated


def sync_readme_files(
    catalog_path: pathlib.Path,
    readme_path: pathlib.Path,
    repository: str,
    standards_repo: str,
    check: bool,
) -> bool:
    catalog_raw = catalog_path.read_text(encoding="utf-8")
    catalog = validate_catalog_shape(json.loads(catalog_raw), repository)
    original = readme_path.read_text(encoding="utf-8").replace("\r\n", "\n").replace("\r", "\n")
    rendered = render_readme(catalog, original, repository, standards_repo)

    if check:
        return original == rendered

    if original != rendered:
        readme_path.write_text(rendered, encoding="utf-8", newline="\n")
    return True


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Synchronize Bilibili_Innocent_Lab_Plugins README.md sections from catalog.json"
    )
    parser.add_argument("--catalog", type=pathlib.Path, default=pathlib.Path("catalog.json"), help="Path to catalog.json")
    parser.add_argument("--readme", type=pathlib.Path, default=pathlib.Path("README.md"), help="Path to README.md")
    parser.add_argument("--repository", default=DEFAULT_REPOSITORY, help="Official plugins repository (<owner>/<repo>)")
    parser.add_argument(
        "--standards-repo",
        default=DEFAULT_STANDARDS_REPO,
        help="Third-party plugin standards repository (<owner>/<repo>)",
    )
    parser.add_argument("--check", action="store_true", help="Verify README.md matches catalog.json without modifying files")
    args = parser.parse_args(argv)

    try:
        in_sync = sync_readme_files(
            catalog_path=args.catalog,
            readme_path=args.readme,
            repository=args.repository,
            standards_repo=args.standards_repo,
            check=args.check,
        )
    except Exception as exc:
        print(f"sync_readme failed: {exc}", file=sys.stderr)
        return 1

    if args.check:
        if not in_sync:
            print(
                f"{args.readme} is out of date with {args.catalog}. "
                "Run scripts/sync_readme.py without --check to regenerate.",
                file=sys.stderr,
            )
            return 1
        print(f"README check OK: {args.readme} matches {args.catalog}")
    else:
        print(f"Synchronized {args.readme} from {args.catalog}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
