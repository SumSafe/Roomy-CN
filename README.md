<p align="center">
  <img src="site/assets/icon-512.png" width="96" alt="Roomy-CN 图标">
</p>

<h1 align="center">Roomy-CN</h1>

<p align="center">
  <b>C 盘满了？该清理了。</b><br>
  用大白话告诉你是什么占满了空间，一键安全清理。
</p>

<p align="center">
  <a href="https://github.com/SumSafe/Roomy-CN/releases/latest"><img alt="下载" src="https://img.shields.io/github/v/release/SumSafe/Roomy-CN?label=下载&color=f4f4f5&labelColor=18181b"></a>
  <a href="https://github.com/SumSafe/Roomy-CN/releases"><img alt="下载量" src="https://img.shields.io/github/downloads/SumSafe/Roomy-CN/total?color=f4f4f5&labelColor=18181b"></a>
  <a href="https://github.com/SumSafe/Roomy-CN/stargazers"><img alt="Star" src="https://img.shields.io/github/stars/SumSafe/Roomy-CN?style=flat&color=f4f4f5&labelColor=18181b"></a>
  <img alt="Windows 10 和 11" src="https://img.shields.io/badge/Windows-10%20%7C%2011-f4f4f5?labelColor=18181b">
  <img alt="许可证 MIT" src="https://img.shields.io/badge/license-MIT-f4f4f5?labelColor=18181b">
</p>

<p align="center">
  <a href="https://github.com/SumSafe/Roomy-CN/releases/latest/download/Roomy-CN-Setup.exe"><b>⬇ 下载 Windows 版</b></a> &nbsp;·&nbsp;
  <a href="https://github.com/SumSafe/Roomy-CN/releases/latest">所有版本</a>
</p>

> ⭐ **如果 Roomy-CN 帮你腾出了空间，点个 Star 让更多人找到它。** 只需一次点击，真的很有帮助。

## 为什么用它

多数清理工具只盯着临时文件和回收站，Windows 自带的工具更是漏掉一大堆。Roomy-CN 连它们通常跳过的空间也一并处理（显卡着色器缓存、应用缓存、Windows 更新残留、被遗忘的 Steam 游戏），而且在你动手之前告诉你**这是什么**、**为什么在这**以及**是否安全**。免费、离线、开源。

## 它能找到什么

| | 类别 | 默认 |
|---|---|---|
| ♻️ | Windows 更新残留、传递优化、Windows 临时文件（需要管理员） | ✅ 安全 |
| 🧩 | 应用缓存：Discord、Spotify、VS Code、Slack、Teams、npm、pip、Yarn、NuGet，以及游戏平台（Steam、Epic、Battle.net、EA App、Ubisoft Connect、Riot Client、GOG Galaxy） | ✅ 安全 |
| 🌐 | 浏览器缓存：Chrome、Edge、Brave、Vivaldi、Firefox、Opera | ✅ 安全 |
| 🕒 | 临时文件（超过一天）、崩溃转储、错误报告、回收站 | ✅ 安全 |
| 🎨 | 显卡着色器缓存（NVIDIA、AMD、Intel、DirectX、Steam） | 安全，默认不勾选 |
| 📦 | 旧安装包和大体积的陈旧下载文件 | 由你决定 |
| 🎮 | 两个多月没玩过的 Steam 游戏（通过 Steam 卸载） | 由你决定 |
| 🪟 | `Windows.old`（打开 Windows 自带的清理工具） | 由你决定 |
| 🗂️ | 已卸载应用残留的 AppData 文件夹（50 MB 以上、3 个月未动） | 由你决定 |
| 💤 | 隐藏的休眠文件，通常有 6–16 GB（通过 Windows 关闭休眠，可在设置中重新开启） | 由你决定 |

另外还有**空间地图**：可以逐级点进任意磁盘文件夹，查看电脑上最大的文件都是谁。

## 后台检查

点击标题栏的齿轮打开**设置**。后台功能都是可选的，默认关闭。

- **让 Roomy-CN 常驻系统托盘：** 关闭窗口后继续保持运行。托盘菜单可以打开、扫描、暂停提醒或退出。
- **随 Windows 启动：** 登录时在托盘静默启动。Roomy-CN 尊重你在 Windows 设置和任务管理器里做出的启动选择。
- **空间不足提醒：** 每 30 或 60 分钟检查一次系统盘。阈值可选 1 到 500 GB（默认 10 GB）。这些检查只读取可用空间。
- **每周缓存检查：** 启用一周后开始，检查临时文件、浏览器缓存、应用缓存和崩溃报告。会等你空闲 5 分钟后进行，在使用电池或你开始使用电脑时暂停，最多运行 5 分钟，稍后可重试。
- **提醒：** 两类检查合计每天最多一条，支持暂停一天和 Windows 通知控制。每周提醒要求至少有 1 GB 可清理内容。查看时始终重新扫描，绝不自动删除。

偏好设置、提醒冷却和暂停时间保存在 `%LOCALAPPDATA%\Roomy-CN\settings.json`。后台检查在 Roomy-CN 打开或驻留托盘时运行。**退出 Roomy-CN** 会停止检查，直到下次启动。提权运行的会话不执行后台检查。演示模式的设置仅临时生效，不注册开机启动，也不发送 Windows 通知。

<p align="center">
  <img src="docs/shots/05-space-map.png" alt="空间地图" width="49%">
  <img src="docs/shots/07-done.png" alt="完成界面" width="49%">
</p>

## 隐私与安全

- **只读扫描。** 在你点击*清理*之前，什么都不会删除。
- **你的文件夹被硬性屏蔽。** 文档、桌面、图片、视频、音乐、下载（作为文件夹）、你的用户目录、Windows 和 Program Files 永远不会被清空。见 [`FileOps.Guard`](src/Roomy/Core/FileOps.cs)。
- **绝不跟随联接点或符号链接**，避免链接把清理器指向意想不到的位置。
- **正在使用的文件会被跳过**，绝不强行删除。唯一的例外是被占用它的应用明确标记为可删除的文件——该文件会被移除，等应用关闭后空间就会回来。
- **"由你决定"的项目默认不勾选**，删除前会再次确认。
- **无遥测、无账号。** Roomy-CN 唯一对外发送的是启动时向 GitHub 请求一次最新版本号，用于提示你有新版本。不下载任何东西，也不发送你电脑的任何信息。可在设置中关闭。如果 Roomy-CN 崩溃，会把错误写到本机的 `%LOCALAPPDATA%\Roomy-CN\crash.log`，方便你附到 issue 里，绝不会发送到任何地方。
- **永久删除还是回收站，由你选。** 默认永久删除，确认前会明确告知。在设置中开启*将「下载」中的文件移入回收站*，就能找回旧安装包和下载文件。文件太大放不进回收站时，Windows 会先询问。
- **无需管理员权限。** Roomy-CN 以普通用户身份运行。只有*Windows 残留*类别（Windows 更新下载、传递优化缓存、Windows 临时文件夹、系统崩溃转储）需要管理员权限，且只有你点击*以管理员身份重启*时才会请求。否则该类别会被跳过。
- **后台检查从不删除。** 它们只读取空闲空间和缓存大小，然后显示提醒。每次清理都由你主动发起。

发现看起来不安全的地方？请[提交 issue](https://github.com/SumSafe/Roomy-CN/issues)。非常欢迎对清理代码做审查。

## 语言

本项目为简体中文汉化版，默认使用**简体中文**，不跟随 Windows 系统语言。如需覆盖，可设置环境变量 `ROOMY_LANG`。

## 安装

从 [Releases](https://github.com/SumSafe/Roomy-CN/releases/latest) 下载 **Roomy-CN-Setup.exe**（按用户安装，无需管理员权限）或 **Roomy-CN-portable.exe**（免安装版）。

需要 Windows 10 2004 版本或更高，或 Windows 11。

> [!IMPORTANT]
> Roomy-CN 仅在 [GitHub](https://github.com/SumSafe/Roomy-CN) 发布。如果某个视频、博客或下载站在其他地址提供 Roomy-CN，请不要运行那个文件：被篡改的清理器可能造成真实损害。

<p align="center">
  <video src="site/assets/video/roomy-demo.mp4" width="860" autoplay muted loop playsinline></video>
</p>

## 自己构建

需要 [.NET 10 SDK](https://dotnet.microsoft.com/download)。

```bash
dotnet run --project src/Roomy                  # 运行
dotnet run --project src/Roomy -- --demo        # 演示数据，可安全录制
```

发布构建（单文件、自包含）：

```bash
dotnet publish src/Roomy -c Release -r win-x64 --self-contained -p:PublishSingleFile=true -p:IncludeNativeLibrariesForSelfExtract=true -p:EnableCompressionInSingleFile=true -o dist
```

常用参数：

| 参数 | 作用 |
|---|---|
| `--demo` | 使用虚构数据。不读取也不改动你电脑上的任何内容。 |
| `--background` | 若已启用后台模式则在托盘启动，否则退出。 |
| `--shots <dir>` | 运行演示并把每个界面的截图保存到 `<dir>`。 |
| `--scan-report <file>` | 执行一次只读扫描，把结果写入文本文件。 |
| `--export-icon <file.ico>` | 生成应用图标。 |

## 项目结构

```
src/Roomy/
  Core/         扫描、清理、Steam 库读取、安全护栏（无 UI）
  ViewModels/   每个界面的状态
  Controls/     动画进度条、数字滚动、加载动画、Logo
  MainWindow    整个界面
installer/      Inno Setup 安装脚本
site/           项目网站
```

## 贡献

欢迎提交 issue 和 pull request。

在 Windows 上运行后台设置与提醒测试：

```bash
dotnet test tests/Roomy.Tests -c Release
```

## 许可证

[MIT](LICENSE) © 2026 SumSafe（基于 krezio 的 Roomy 汉化修改）
