<div align="center">

<img src="banner.svg" alt="Bilibili Innocent Lab Plugin Repository" width="100%">

[![最新版本](https://img.shields.io/github/v/release/jichuo1/Bilibili_Innocent_Lab_Plugins?style=flat-square&color=00AEEC&label=%E6%9C%80%E6%96%B0%E7%89%88%E6%9C%AC&labelColor=2d3a55)](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases/latest)
[![插件格式](https://img.shields.io/badge/%E6%A0%BC%E5%BC%8F-.bilp-FB7299?style=flat-square&labelColor=2d3a55)](#安全与校验)
[![支持架构](https://img.shields.io/badge/ABI-arm64--v8a%20%7C%20armeabi--v7a-2d3a55?style=flat-square&labelColor=2d3a55)](#官方插件)
[![主项目](https://img.shields.io/badge/%E4%B8%BB%E9%A1%B9%E7%9B%AE-Bilibili%20Innocent%20Lab-00AEEC?style=flat-square&labelColor=2d3a55)](https://github.com/jichuo1/Bilibili_Innocent_Lab)
[![交流群](https://img.shields.io/badge/Telegram-%E4%BA%A4%E6%B5%81%E7%BE%A4-26A5E4?style=flat-square&logo=telegram&labelColor=2d3a55)](https://t.me/Bilibili_Innocent_Lab)

### 面向 Bilibili Innocent Lab 的官方扩展插件仓库

神经网络语音降噪 · 实时视频插帧 · 官方签名扩展包<br>
与主模块体积解耦，按需在模块内一键下载安装或离线导入

[返回主仓库](https://github.com/jichuo1/Bilibili_Innocent_Lab) · [下载插件 Release](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases) · [反馈问题](https://github.com/jichuo1/Bilibili_Innocent_Lab/issues) · [交流群组](https://t.me/Bilibili_Innocent_Lab)

</div>

---

<details>
<summary><b>目录导航</b></summary>

<br>

| 分类 | 内容 |
| --- | --- |
| **概览与目录** | [仓库简介](#仓库简介) · [官方插件](#官方插件) |
| **使用指引** | [安装与管理](#安装与管理) · [模块内在线安装](#模块内在线安装) · [手动导入离线包](#手动导入离线包) |
| **信任与帮助** | [安全与校验](#安全与校验) · [常见问题](#常见问题) · [声明与许可](#声明与许可) |

</details>

---

## 仓库简介

本仓库是 **[Bilibili Innocent Lab](https://github.com/jichuo1/Bilibili_Innocent_Lab)** 的官方插件分发仓库，用于单独托管体积较大的神经网络模型与音视频处理运行时。

| 特点 | 说明 |
| --- | --- |
| **主模块轻量** | 核心安装包不捆绑大型模型与媒体引擎，仅需对应功能的用户按需获取 |
| **按需独立更新** | 语音增强与插帧插件可单独升级或回滚，不必每次等待主模块整体更新 |
| **安装前验签** | 所有官方扩展包均附带数字签名与完整摘要核对，保障来源可靠 |

> [!IMPORTANT]
> 本仓库中的 `.bilp` 插件包不能作为独立 App 安装，需配合主模块 **Bilibili Innocent Lab** 加载使用。启用、停用、卸载或解除隔离等状态变更，将在**冷重启官方哔哩哔哩（`tv.danmaku.bili`）**后生效；插件内部参数调整后即时保存。

---

## 官方插件

当前最新发布版本：[**`v1.0.0`**](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases/tag/v1.0.0)

| 插件名称 | 功能说明 | 支持架构 | 当前版本 | 体积 | 下载链接 |
| --- | --- | :---: | :---: | :---: | :---: |
| **GTCRN 神经网络语音增强（ONNX Runtime）**<br>`com.bilab.plugin.audio.ort` | 提供 GTCRN 语音模型与神经降噪运行时，启用播放器语音降噪与人声增强 | `arm64-v8a`<br>`armeabi-v7a` | `v1.0.0` | `23.65 MiB` | [下载 `.bilp`](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases/download/v1.0.0/bilab-audio-ort-v1.0.0.bilp) |
| **视频实时插帧运行时（QCOM & RIFE v4.6）**<br>`com.bilab.plugin.frame.rife` | 提供 QCOM 运动块匹配与 RIFE v4.6 插帧引擎及模型权重，提升播放流畅度 | `arm64-v8a`<br>`armeabi-v7a` | `v1.0.0` | `16.50 MiB` | [下载 `.bilp`](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases/download/v1.0.0/bilab-frame-rife-v1.0.0.bilp) |

<details>
<summary><b>展开 <code>v1.0.0</code> 文件校验值（SHA-256）</b></summary>

<br>

完整校验清单可在 [v1.0.0 SHA256SUMS.txt](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases/download/v1.0.0/SHA256SUMS.txt) 查看：

| 插件 ID | 包文件名 | `SHA-256` |
| --- | --- | --- |
| `com.bilab.plugin.audio.ort` | `bilab-audio-ort-v1.0.0.bilp` | `efad1485f101594865c6fa79497b08f94910394f16d8d3ea51c79ffa1975257c` |
| `com.bilab.plugin.frame.rife` | `bilab-frame-rife-v1.0.0.bilp` | `e1558f5427d22bf154af99b5800864a145c9136a91baa2c8023fb56ddc79630f` |

</details>

---

## 安装与管理

### 模块内在线安装

推荐直接在模块设置的在线列表中一键获取：

| 步骤 | 操作说明 |
| :---: | --- |
| **1** | 确保已安装并激活最新版主模块 **Bilibili Innocent Lab** |
| **2** | 打开「**设置主页 → 插件管理**」进入完整管理页；也可在**播放器语音增强**、**实时插帧**或**诊断中心**打开快捷面板（支持一键切换「**完整界面**」） |
| **3** | 在「**官方插件仓库**」栏点击「**刷新**」，找到目标插件后点击「**下载并安装**」 |
| **4** | 在安装确认预览中核对插件信息后确认安装；已安装插件可随时进行**版本回滚**、启停开关、参数设置或**卸载** |
| **5** | 安装或开关变更完成后，**强行停止并冷重启官方哔哩哔哩**即可生效 |

### 手动导入离线包

如遇在线下载缓慢或需要在无网环境部署，可手动下载文件后导入：

| 步骤 | 操作说明 |
| :---: | --- |
| **1** | 从 [Releases 页面](https://github.com/jichuo1/Bilibili_Innocent_Lab_Plugins/releases) 下载所需的 `.bilp` 插件包 |
| **2** | 进入模块「**插件管理**」（或快捷面板），点击左下角「**导入 .bilp**」选择本地文件 |
| **3** | 确认安装预览弹窗中的签名与版本提示后完成安装，冷重启哔哩哔哩生效 |

> [!TIP]
> 在线列表与下载均支持多镜像源自动切换回落及断点续传；若网络中途断开，重新点击「**下载并安装**」即可从断点继续。

---

## 安全与校验

- **官方签名核验**：插件包在安装或导入前均由主模块校验官方数字签名与完整性，来源不明或被篡改的扩展包会被直接拦截。
- **下载摘要比对**：在线下载落盘前后自动核对完整 `SHA-256` 校验值，若校验不一致将自动清理残余文件并提示重试。
- **异常自动隔离**：当插件因版本不匹配或运行故障在启动阶段连续报错时，模块会自动将其置入「**已隔离**」状态，防止影响哔哩哔哩正常打开。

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
- 若属于临时启动保护触发，确认主模块与客户端环境正常后可点击「**解除隔离**」，随后重启哔哩哔哩即可。

</details>

<details>
<summary><b>可以自己导入非官方签名的插件包吗？</b></summary>

<br>

为保障宿主应用与账号环境安全，含可运行程序组件的扩展包必须携带官方或受信任公钥签名，未签名或签名不匹配的文件无法导入安装；仅纯规则类配置包允许按规范格式手动导入。

</details>

---

## 声明与许可

- 使用本仓库分发的插件及主模块功能前，请仔细阅读主仓库的 [**声明与风险**](https://github.com/jichuo1/Bilibili_Innocent_Lab#声明与风险)。
- 如遇到下载失败、版本兼容或运行时异常，请在 [主仓库 Issues](https://github.com/jichuo1/Bilibili_Innocent_Lab/issues) 中附带复现信息与脱敏诊断记录反馈。
- 本仓库发布的插件包内所包含的第三方开源引擎与模型权重（如 ONNX Runtime、GTCRN、ncnn、RIFE v4.6 等）均保留其原有开源协议。
