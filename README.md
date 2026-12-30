<div align="center">

<img src="banner.svg" alt="Bilibili Innocent Lab Plugin Repository" width="100%">

<!-- BEGIN:AUTO_HEADER_BADGES -->
[![插件收录](https://img.shields.io/badge/%E5%AE%98%E6%96%B9%E6%8F%92%E4%BB%B6-6%20%E4%B8%AA-00AEEC?style=flat-square&labelColor=2d3a55)](#官方插件)
[![插件格式](https://img.shields.io/badge/%E6%A0%BC%E5%BC%8F-.bilp%20v2-FB7299?style=flat-square&labelColor=2d3a55)](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugin_Standard/blob/main/docs/bilp-format.md)
[![支持架构](https://img.shields.io/badge/ABI-arm64--v8a%20%7C%20armeabi--v7a%20%7C%20Pure%20DEX-2d3a55?style=flat-square&labelColor=2d3a55)](#官方插件)
[![主项目](https://img.shields.io/badge/%E4%B8%BB%E9%A1%B9%E7%9B%AE-Bilibili%20Innocent%20Lab-00AEEC?style=flat-square&logo=github&labelColor=2d3a55)](https://github.com/jichuo1/Bilibili_Innocent_Lab)
[![开发标准](https://img.shields.io/badge/%E5%BC%80%E5%8F%91%E6%A0%87%E5%87%86-Plugin%20Standard-FB7299?style=flat-square&logo=github&labelColor=2d3a55)](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugin_Standard)
[![Releases](https://img.shields.io/badge/GitHub-Releases-2d3a55?style=flat-square&logo=github&labelColor=2d3a55)](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases)
[![交流群](https://img.shields.io/badge/Telegram-%E4%BA%A4%E6%B5%81%E7%BE%A4-26A5E4?style=flat-square&logo=telegram&labelColor=2d3a55)](https://t.me/Bilibili_Innocent_Lab)
<!-- END:AUTO_HEADER_BADGES -->

[![License: AGPLNC-3.0-Strict](https://img.shields.io/badge/License-AGPLNC--3.0--Strict-darkred.svg)](LICENSE)
[![License: Apache 2.0-NC](https://img.shields.io/badge/License-Apache_2.0--NC-red.svg)](LICENSE-APACHENC)
[![License: AGPL-3.0-or-later](https://img.shields.io/badge/License-AGPL--3.0--or--later-blue.svg)](LICENSE-AGPL-3.0)

### 面向 Bilibili Innocent Lab 的官方扩展插件仓库

语音增强 · 视频插帧 · AI 评论分类 · 商单跳过<br>
与主模块体积解耦，按需在模块内一键下载安装或离线导入

[返回主仓库](https://github.com/jichuo1/Bilibili_Innocent_Lab) · [下载插件 Release](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases) · [第三方插件开发标准](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugin_Standard) · [反馈问题](https://github.com/jichuo1/Bilibili_Innocent_Lab/issues) · [交流群组](https://t.me/Bilibili_Innocent_Lab)

</div>

---

<details>
<summary><b>目录导航</b></summary>

<br>

| 分类 | 内容 |
| --- | --- |
| **概览与目录** | [仓库简介](#仓库简介) · [官方插件](#官方插件) · [第三方插件开发标准](#第三方插件开发标准) |
| **使用指引** | [安装与管理](#安装与管理) · [模块内在线安装](#模块内在线安装) · [手动导入离线包](#手动导入离线包) |
| **信任与帮助** | [安全与校验](#安全与校验) · [常见问题](#常见问题) · [声明与许可](#声明与许可) |

</details>

---

## 仓库简介

本仓库是 **[Bilibili Innocent Lab](https://github.com/jichuo1/Bilibili_Innocent_Lab)** 的官方插件分发仓库，用于单独托管模块化扩展插件、神经网络模型与音视频处理运行时。

| 特点 | 说明 |
| --- | --- |
| **主模块轻量** | 核心安装包不捆绑大型模型与媒体引擎，仅需对应功能的用户按需获取 |
| **按需独立更新** | 语音增强、视频插帧、AI 评论分类与商单跳过均可单独升级或回滚，不必每次等待主模块整体更新 |
| **按能力惰性物化** | `.bilp v2` 容器按实际启用能力与设备 ABI 按需提取原生库与 DEX，零冗余占用 |
| **安装前验签** | 所有官方扩展包均附带数字签名与完整摘要核对，保障来源可靠 |

> [!IMPORTANT]
> 本仓库中的 `.bilp` 插件包不能作为独立 App 安装，需配合主模块 **Bilibili Innocent Lab** 加载使用。启用、停用、卸载或解除隔离等状态变更，将在**冷重启官方哔哩哔哩（`tv.danmaku.bili`）**后生效；插件内部参数调整后即时保存。

---

## 官方插件

<!-- BEGIN:AUTO_PLUGINS_SUMMARY -->
目录最近同步：`2026-12-30T17:22:01Z` · 当前共收录 **6** 个官方签名 `.bilp` 插件（各插件采用独立 Release Tag 发布，完整版本归档见 [Releases 页面](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases)）。
<!-- END:AUTO_PLUGINS_SUMMARY -->

<!-- BEGIN:AUTO_PLUGINS_TABLE -->
| 插件名称 | 功能说明 | 支持架构 | 当前版本 | 体积 | 下载链接 |
| --- | --- | :---: | :---: | :---: | :---: |
| **GTCRN 神经网络语音增强（ONNX Runtime）**<br>`com.bilab.plugin.audio.ort` | 提供 GTCRN DNS3 ONNX 模型与 ONNX Runtime 原生运行时，启用播放器神经降噪与人声增强。 | `arm64-v8a`<br>`armeabi-v7a` | `v1.0.2`<br><sub>API 1</sub> | `25.25 MiB` | [下载 `.bilp`](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases/download/audio-ort-v1.0.2/bilab-audio-ort-v1.0.2.bilp) |
| **视频实时插帧运行时（QCOM & RIFE v4.22 Lite）**<br>`com.bilab.plugin.frame.rife` | 提供 QCOM 运动块匹配与 RIFE v4.22 Lite Vulkan/ncnn 插帧引擎、窗口几何库及模型权重。 | `arm64-v8a`<br>`armeabi-v7a` | `v1.1.1`<br><sub>API 2</sub> | `15.06 MiB` | [下载 `.bilp`](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases/download/frame-rife-v1.1.1/bilab-frame-rife-v1.1.1.bilp) |
| **AI 评论分类器运行时（OjinjinNet + MeguvizCAC）**<br>`com.bilab.plugin.comment.classifier` | 提供精简版 ONNX Runtime 原生推理运行时与统一分词/级联推理引擎，零权重打包，支持按需下载 OjinjinNet、MeguvizCAC 与自定义本地模型。 | `arm64-v8a`<br>`armeabi-v7a` | `v1.1.3`<br><sub>API 2</sub> | `25.28 MiB` | [下载 `.bilp`](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases/download/comment-classifier-v1.1.3/bilab-comment-classifier-v1.1.3.bilp) |
| **商单片段跳过（SponsorBlock）**<br>`com.bilab.plugin.sponsorblock` | 独立纯 DEX 商单片段跳过插件，内置 3 个社区服务器预设（bsb.prts.cc、bsb.nkbe.top、bsb.mugendaimewtype.com）与可选自定义 HTTPS 地址，可在插件设置中切换。 | `纯 DEX（全架构）` | `v1.0.0`<br><sub>API 2</sub> | `18.28 KiB` | [下载 `.bilp`](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases/download/sponsorblock-v1.0.0/bilab-sponsorblock-v1.0.0.bilp) |
| **超分自动场景识别运行时（MobileNetV3-Small INT8）**<br>`com.bilab.plugin.visual.sr_cls` | 提供 MobileNetV3-Small INT8（BIL2）场景识别权重与 ARM NEON 原生推理库，仅在开启「画质增强 → 实时自动」时按需加载，动态切换 2D 动漫与实拍/通用超分方案。 | `arm64-v8a`<br>`armeabi-v7a` | `v1.0.0`<br><sub>API 2</sub> | `1.16 MiB` | [下载 `.bilp`](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases/download/visual-sr-cls-v1.0.0/bilab-visual-sr-cls-v1.0.0.bilp) |
| **评论可见性核验**<br>`com.bilab.plugin.comment.visibility` | 独立纯 DEX 评论可见性核验插件，采用多端点匿名公开查询（seek/dialog/jump/reply），支持发评后自动核验、延迟复查“秋后算账”、评论区精选/关闭识别与官方申诉入口。 | `纯 DEX（全架构）` | `v1.0.0`<br><sub>API 2</sub> | `78.57 KiB` | [下载 `.bilp`](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases/download/comment-visibility-v1.0.0/bilab-comment-visibility-v1.0.0.bilp) |
<!-- END:AUTO_PLUGINS_TABLE -->

<!-- BEGIN:AUTO_CHECKSUMS -->
<details>
<summary><b>展开各官方插件当前版本文件校验值（SHA-256）</b></summary>

<br>

| 插件 ID | 包文件名 | Release Tag | 字节大小 | `SHA-256` |
| --- | --- | :---: | :---: | --- |
| `com.bilab.plugin.audio.ort` | `bilab-audio-ort-v1.0.2.bilp` | [`audio-ort-v1.0.2`](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases/tag/audio-ort-v1.0.2) ([校验清单](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases/download/audio-ort-v1.0.2/SHA256SUMS.txt)) | `26476670` | `cbb45f53d5243870e12f6a6e2f406a55280aa56bf96665231e34e1d724dd1957` |
| `com.bilab.plugin.frame.rife` | `bilab-frame-rife-v1.1.1.bilp` | [`frame-rife-v1.1.1`](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases/tag/frame-rife-v1.1.1) ([校验清单](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases/download/frame-rife-v1.1.1/SHA256SUMS.txt)) | `15796699` | `549f1d1af01a0c14d53d0b49f3836d56d46df3cefb5e68fd61c93cad2bb24c67` |
| `com.bilab.plugin.comment.classifier` | `bilab-comment-classifier-v1.1.3.bilp` | [`comment-classifier-v1.1.3`](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases/tag/comment-classifier-v1.1.3) ([校验清单](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases/download/comment-classifier-v1.1.3/SHA256SUMS.txt)) | `26503183` | `723f07054a8001b1406b2a71f62054dbc8c27e2ae6064af743469181ea2caa56` |
| `com.bilab.plugin.sponsorblock` | `bilab-sponsorblock-v1.0.0.bilp` | [`sponsorblock-v1.0.0`](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases/tag/sponsorblock-v1.0.0) ([校验清单](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases/download/sponsorblock-v1.0.0/SHA256SUMS.txt)) | `18722` | `9be5503e9545dba7fa0014fb30b35897af1f1363b064babb10fb4d9909817f3d` |
| `com.bilab.plugin.visual.sr_cls` | `bilab-visual-sr-cls-v1.0.0.bilp` | [`visual-sr-cls-v1.0.0`](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases/tag/visual-sr-cls-v1.0.0) ([校验清单](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases/download/visual-sr-cls-v1.0.0/SHA256SUMS.txt)) | `1214826` | `2dfb52045bac2fdad84b12517c38eef23bda81a193d142418943324c93110d16` |
| `com.bilab.plugin.comment.visibility` | `bilab-comment-visibility-v1.0.0.bilp` | [`comment-visibility-v1.0.0`](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases/tag/comment-visibility-v1.0.0) ([校验清单](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases/download/comment-visibility-v1.0.0/SHA256SUMS.txt)) | `80454` | `477645127a181d7b58189ce1eb5b9b8c031ea956f74da8fde2a2fbb0f95d0a85` |

</details>
<!-- END:AUTO_CHECKSUMS -->

---

## 第三方插件开发标准

希望自行开发第三方扩展插件、制作 `.bilgroup` 插件组或对接兼容仓库格式，请参阅官方独立标准仓库：

- **[Bilibili_Innocent_Lab_Plugin_Standard](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugin_Standard)** — 收录 `.bilp` v1/v2 容器规范、`:plugin-api` SPI 契约、`HostCapabilityCatalog` / `HostHookPointCatalog` 能力目录、`.bilgroup` 插件组格式、`catalog.json` v1 协议及对应的 JSON Schema 与验证指南。

---

## 安装与管理

### 模块内在线安装

推荐直接在模块设置的在线列表中一键获取：

| 步骤 | 操作说明 |
| :---: | --- |
| **1** | 确保已安装并激活最新版主模块 **Bilibili Innocent Lab** |
| **2** | 打开「**设置主页 → 插件管理**」进入完整管理页；也可在**播放器语音增强**、**实时插帧**、**评论分类**或**商单跳过**相关入口打开快捷面板（支持一键切换「**完整界面**」） |
| **3** | 在「**官方插件仓库**」栏点击「**刷新**」，找到目标插件后点击「**下载并安装**」 |
| **4** | 在安装确认预览中核对插件信息、所需权限与信任来源后确认安装；已安装插件可随时进行**版本回滚**、启停开关、参数设置、加入**插件组**或**卸载** |
| **5** | 安装或开关变更完成后，**强行停止并冷重启官方哔哩哔哩**即可生效 |

### 手动导入离线包

如遇在线下载缓慢或需要在无网环境部署，可手动下载文件后导入：

| 步骤 | 操作说明 |
| :---: | --- |
| **1** | 从 [Releases 页面](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases) 下载所需的 `.bilp` 插件包（或导出的 `.bilgroup` 插件组归档） |
| **2** | 进入模块「**插件管理**」（或快捷面板），点击左下角「**导入 .bilp**」选择本地文件（或进入插件组页面导入 `.bilgroup`） |
| **3** | 确认安装预览弹窗中的签名、权限与版本提示后完成安装，冷重启哔哩哔哩生效 |

> [!TIP]
> 在线列表与下载均支持多镜像源自动切换回落及断点续传；若网络中途断开，重新点击「**下载并安装**」即可从断点继续。

---

## 安全与校验

- **官方签名核验**：插件包在安装或导入前均由主模块校验数字签名与完整性，官方在线列表仅接受官方根私钥签名的扩展包，来源不明或被篡改的文件会被直接拦截。
- **下载摘要比对**：在线下载落盘前后自动核对完整 `SHA-256` 校验值，若校验不一致将自动清理残余文件并提示重试。
- **异常自动隔离**：当插件在启动阶段连续报错或回调异常达到熔断阈值时，模块会自动将其置入「**已隔离**」状态，防止影响哔哩哔哩正常打开。

<details>
<summary><b>官方根签名公钥指纹</b></summary>

<br>

主模块内建信任以下公开公钥指纹，仅用于验证官方插件包签名有效性：

| 标识 | 算法 | Public Key SHA-256 |
| --- | --- | --- |
| `bilab-root-ecdsa-p256-v1` | `SHA256withECDSA` | `ab1415952b7811668389e4cc46cfbf2086de8b61ed644f03437ecc686eca63c7` |
| `bilab-root-ed25519-v1` | `Ed25519` | `2fcc3e809b5443600f1fdbefb194d6e76d7abc31deac89b7de9092824af9e058` |

</details>

---

## 常见问题

<details>
<summary><b>点击「刷新」提示无法获取官方插件列表怎么办？</b></summary>

<br>

可先检查网络连接或切换代理后点击「**重试**」；若仍无法加载列表，可直接打开本仓库 [Releases 页面](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases) 下载 `.bilp` 文件，再通过插件管理页左下角「**导入 .bilp**」手动安装。

</details>

<details>
<summary><b>安装插件或打开开关后，哔哩哔哩内为什么没有立刻生效？</b></summary>

<br>

功能插件仅在哔哩哔哩冷启动时加载。完成安装、更新、回滚、停用或解除隔离后，请在模块内执行重启提示，或前往系统应用设置中**强行停止哔哩哔哩后再重新打开**。

</details>

<details>
<summary><b>插件状态显示「已隔离」怎么处理？</b></summary>

<br>

打开对应插件卡片即可查看隔离说明：
- 若提示版本或架构不兼容，请刷新官方列表并安装最新适配版本；
- 若属于临时启动保护或回调熔断触发，确认主模块与客户端环境正常后可点击「**解除隔离**」，随后重启哔哩哔哩即可。

</details>

<details>
<summary><b>可以自己导入非官方签名的插件包吗？</b></summary>

<br>

在线官方仓库仅接受官方根私钥签名的 `.bilp` 扩展包；手动导入本地 `.bilp` 或 `.bilgroup` 时，允许安装符合 [插件开发标准](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugin_Standard) 的第三方自签名包（需携带 `META-INF/BILP_SIGNER.json` + `META-INF/BILP_SIG.json` 且不得冒用 `com.bilab.*` / `com.bilibili_innocent_lab.*` 官方包名）以及纯规则声明包（`DECLARATIVE_BUNDLE`），并在安装预览弹窗中明确标注信任来源、权限与潜在冲突，由用户逐项审阅确认。

</details>

---

## 声明与许可

- 使用本仓库分发的插件及主模块功能前，请仔细阅读主仓库的 [**声明与风险**](https://github.com/jichuo1/Bilibili_Innocent_Lab#声明与风险)。
- 如遇到下载失败、版本兼容或运行时异常，请在 [主仓库 Issues](https://github.com/jichuo1/Bilibili_Innocent_Lab/issues) 中附带复现信息与脱敏诊断记录反馈。
- 本仓库发布的插件包内所包含的第三方开源引擎与模型权重（如 ONNX Runtime、GTCRN、ncnn、RIFE v4.6 等）均保留其原有开源协议。
- 本仓库原创内容（目录、脚本与说明）采用多协议可选发布（使用者可任选其一遵守）：[AGPLNC-3.0-Strict](LICENSE)（`LicenseRef-AGPLNC-3.0-Strict`）、[Apache 2.0-NC](LICENSE-APACHENC)（`LicenseRef-Apache-2.0-NC`）或[GNU Affero General Public License v3.0 or later](LICENSE-AGPL-3.0)（`AGPL-3.0-or-later`，与主仓库一致）。组合 SPDX 表达式：`LicenseRef-AGPLNC-3.0-Strict OR LicenseRef-Apache-2.0-NC OR AGPL-3.0-or-later`。
