# 为 Roomy-CN 做贡献

感谢你愿意帮忙。Roomy-CN 会删除用户电脑上的文件，所以每一处改动都必须有人读过、运行过、理解过。

## 在提交 Pull Request 之前

- **Bug 修复：** 直接开 PR。
- **翻译：** Roomy-CN 默认简体中文，**暂时不接受新语言**。对现有语言的修正欢迎提交。
- **其他任何改动**（新功能、重构、性能调整、"清理代码"）：先开一个 [issue](https://github.com/SumSafe/Roomy-CN/issues) 并等待同意。未经请求的这类改动通常会被关闭。
- **保持改动小。** 一个 PR 只做一件事。涉及很多无关内容的大 PR 难以安全审查，会被关闭。

## 每个 Pull Request 都需要

- **你亲自运行过。** 构建 Roomy-CN，在真实的 Windows 电脑上试用你改过的部分，而不只是跑测试。
- **测试通过：** `dotnet test tests/Roomy.Tests -c Release`。
- **诚实的描述。** 说明你改了什么、为什么改、具体验证了什么。如果改动影响行为，即使很小也要明确说出来。
- **不要更改删除逻辑**（清理目标、护栏、联接点和受保护文件夹检查），除非先有 issue 讨论过。

可以使用 AI 工具，但你要对每一行负责。看起来是机器生成、未经测试，或描述与代码不符的 PR，会被关闭且不做详细审查。

## 翻译

所有文本都在 `src/Roomy/Localization/strings.json`。简体中文是默认（neutral）语言，英文及其他语言是卫星资源。修正翻译时编辑这个文件，然后运行 `node tools/strings.mjs` 重新生成，参见[本地化指南](src/Roomy/Localization/README.md)。

## 报告 Bug

使用 [issue 模板](https://github.com/SumSafe/Roomy-CN/issues/new/choose)。如果 Roomy-CN 崩溃了，请附上 `%LOCALAPPDATA%\Roomy-CN\crash.log`。

## 安全问题

如果你发现可能导致 Roomy-CN 删错文件的问题，请在 issue 中描述并附上复现步骤。
