#!/usr/bin/env python3
"""Unit tests for scripts/sync_readme.py."""

from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

SCRIPT_DIR = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))

import sync_readme  # noqa: E402


SAMPLE_CATALOG = {
    "schemaVersion": 1,
    "generatedAt": "2026-12-08T16:42:33Z",
    "repository": "jichuo1/Bilibili_Innocent_Lab_Plugins",
    "plugins": [
        {
            "pluginId": "com.bilab.plugin.audio.ort",
            "displayName": "GTCRN ONNX Runtime Audio Enhancer",
            "displayNameZh": "GTCRN 神经网络语音增强（ONNX Runtime）",
            "summary": "Speech denoising runtime.",
            "summaryZh": "提供 GTCRN DNS3 ONNX 模型与 ONNX Runtime 原生运行时。",
            "versionCode": 2,
            "versionName": "1.0.1",
            "minHostVersionCode": 1,
            "minApiLevel": 1,
            "maxApiLevel": 1,
            "supportedAbis": ["arm64-v8a", "armeabi-v7a"],
            "fileName": "bilab-audio-ort-v1.0.1.bilp",
            "sizeBytes": 24803304,
            "sha256": "2d17ec52afb90e7d58bda2a46c7a51953a4603e120d72856ad8043d2ab365881",
            "releaseTag": "audio-ort-v1.0.1",
            "downloadUrls": [
                "https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases/download/audio-ort-v1.0.1/bilab-audio-ort-v1.0.1.bilp"
            ],
        },
        {
            "pluginId": "com.bilab.plugin.sponsorblock",
            "displayName": "SponsorBlock",
            "displayNameZh": "商单片段跳过（SponsorBlock）",
            "summary": "Pure-DEX SponsorBlock client.",
            "summaryZh": "纯 DEX 商单片段跳过插件 | 支持自定义镜像\n换行测试。",
            "versionCode": 1,
            "versionName": "1.0.0",
            "minHostVersionCode": 1,
            "minApiLevel": 2,
            "maxApiLevel": 2,
            "supportedAbis": [],
            "fileName": "bilab-sponsorblock-v1.0.0.bilp",
            "sizeBytes": 18722,
            "sha256": "9be5503e9545dba7fa0014fb30b35897af1f1363b064babb10fb4d9909817f3d",
            "releaseTag": "sponsorblock-v1.0.0",
            "downloadUrls": [
                "https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases/download/sponsorblock-v1.0.0/bilab-sponsorblock-v1.0.0.bilp"
            ],
        },
    ],
}

TEMPLATE_README = f"""# Header

{sync_readme.BEGIN_BADGES}
{sync_readme.END_BADGES}

## 官方插件

{sync_readme.BEGIN_SUMMARY}
{sync_readme.END_SUMMARY}

{sync_readme.BEGIN_TABLE}
{sync_readme.END_TABLE}

{sync_readme.BEGIN_CHECKSUMS}
{sync_readme.END_CHECKSUMS}

## Tail
Preserved manual text.
"""


class SyncReadmeTest(unittest.TestCase):
    def _write_fixture(self, tmp: pathlib.Path, catalog: dict = SAMPLE_CATALOG, readme: str = TEMPLATE_README) -> tuple[pathlib.Path, pathlib.Path]:
        catalog_path = tmp / "catalog.json"
        readme_path = tmp / "README.md"
        catalog_path.write_text(json.dumps(catalog, ensure_ascii=False, indent=2), encoding="utf-8")
        readme_path.write_text(readme, encoding="utf-8")
        return catalog_path, readme_path

    def test_generate_and_check_pass(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = pathlib.Path(td)
            catalog_path, readme_path = self._write_fixture(tmp)

            res = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPT_DIR / "sync_readme.py"),
                    "--catalog",
                    str(catalog_path),
                    "--readme",
                    str(readme_path),
                    "--repository",
                    "jichuo1/Bilibili_Innocent_Lab_Plugins",
                    "--standards-repo",
                    "jichuo1/Bilibili_Innocent_Lab_Plugin_Standard",
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(res.returncode, 0, res.stderr)

            content = readme_path.read_text(encoding="utf-8")
            self.assertIn("com.bilab.plugin.audio.ort", content)
            self.assertIn("com.bilab.plugin.sponsorblock", content)
            self.assertIn("`纯 DEX（全架构）`", content)
            self.assertIn("`23.65 MiB`", content)
            self.assertIn("`18.28 KiB`", content)
            self.assertIn("arm64--v8a%20%7C%20armeabi--v7a%20%7C%20Pure%20DEX", content)
            self.assertIn("Preserved manual text.", content)
            self.assertIn("jichuo1/Bilibili_Innocent_Lab_Plugin_Standard", content)

            chk = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPT_DIR / "sync_readme.py"),
                    "--check",
                    "--catalog",
                    str(catalog_path),
                    "--readme",
                    str(readme_path),
                    "--repository",
                    "jichuo1/Bilibili_Innocent_Lab_Plugins",
                    "--standards-repo",
                    "jichuo1/Bilibili_Innocent_Lab_Plugin_Standard",
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(chk.returncode, 0, chk.stderr)

    def test_deterministic_and_check_fails_when_stale(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = pathlib.Path(td)
            catalog_path, readme_path = self._write_fixture(tmp)

            sync_readme.sync_readme_files(
                catalog_path,
                readme_path,
                "jichuo1/Bilibili_Innocent_Lab_Plugins",
                "jichuo1/Bilibili_Innocent_Lab_Plugin_Standard",
                check=False,
            )
            first = readme_path.read_bytes()

            sync_readme.sync_readme_files(
                catalog_path,
                readme_path,
                "jichuo1/Bilibili_Innocent_Lab_Plugins",
                "jichuo1/Bilibili_Innocent_Lab_Plugin_Standard",
                check=False,
            )
            second = readme_path.read_bytes()
            self.assertEqual(first, second)

            stale = readme_path.read_text(encoding="utf-8").replace("`v1.0.1`", "`v0.9.0`")
            readme_path.write_text(stale, encoding="utf-8")

            chk = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPT_DIR / "sync_readme.py"),
                    "--check",
                    "--catalog",
                    str(catalog_path),
                    "--readme",
                    str(readme_path),
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertNotEqual(chk.returncode, 0)

    def test_markdown_escaping_and_custom_repos(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = pathlib.Path(td)
            custom_catalog = json.loads(json.dumps(SAMPLE_CATALOG))
            custom_catalog["repository"] = "fork-user/custom-plugins"
            for entry in custom_catalog["plugins"]:
                entry["downloadUrls"] = [
                    u.replace("jichuo1/Bilibili_Innocent_Lab_Plugins", "fork-user/custom-plugins")
                    for u in entry["downloadUrls"]
                ]
            catalog_path, readme_path = self._write_fixture(tmp, catalog=custom_catalog)

            sync_readme.sync_readme_files(
                catalog_path,
                readme_path,
                "fork-user/custom-plugins",
                "fork-user/custom-standard",
                check=False,
            )
            rendered = readme_path.read_text(encoding="utf-8")
            self.assertIn("纯 DEX 商单片段跳过插件 \\| 支持自定义镜像 换行测试。", rendered)
            self.assertIn("https://github.com/fork-user/custom-standard", rendered)
            self.assertIn("https://github.com/fork-user/custom-plugins/releases", rendered)

    def test_missing_marker_raises(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tmp = pathlib.Path(td)
            catalog_path, readme_path = self._write_fixture(tmp, readme="# Missing markers\n")
            with self.assertRaises(ValueError):
                sync_readme.sync_readme_files(
                    catalog_path,
                    readme_path,
                    "jichuo1/Bilibili_Innocent_Lab_Plugins",
                    "jichuo1/Bilibili_Innocent_Lab_Plugin_Standard",
                    check=False,
                )


if __name__ == "__main__":
    unittest.main(verbosity=2)
