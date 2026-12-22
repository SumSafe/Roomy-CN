# 本地化

所有面向用户的文本都在 `strings.json` 里：每个键一条记录，包含默认简体中文文本（`zh-Hans`，必需，作为 neutral 资源嵌入主程序集）以及各语言字段（`en`、`ru`、`pt-BR`、`vi`）。生成的文件由它产出：

- `S.g.cs` —— 强类型访问器（`S.ScanMyPc`），供代码和 XAML 使用。
- `Strings.resx`（简体中文，neutral）、`Strings.en.resx`、`Strings.ru.resx`、`Strings.zh-Hans.resx`、`Strings.pt-BR.resx`、`Strings.vi.resx` —— 软件运行时加载的语言目录。

Roomy-CN 默认简体中文，不跟随 Windows 系统语言。缺少某种翻译的字符串会回退到简体中文，生成器会打印警告列出它们，因此新文本可以先落地，翻译随后跟上。

编辑 `strings.json` 后重新生成：

```bash
node tools/strings.mjs
```

## 使用字符串

```csharp
// 普通字符串
Title = S.CatRecycle;

// 带占位符的模板（顺序按翻译需要安排）
Detail = Loc.Format("DownloadedAgo", Format.Ago(t));

// 复数：俄语有一/少/多三种形式，中文只用一种
Detail = $"{count:N0} {Loc.Items(count)}";
```

```xml
<TextBlock Text="{x:Static loc:S.ScanMyPc}" />
```

## 添加语言

1. 给 `strings.json` 的每条记录加一个语言字段（例如 `"de": "..."`）。区域名遵循 .NET 规范：`ru`、`de`、`pt-BR`、`zh-Hans`。
2. 把该语言加入 `tools/strings.mjs` 的 `catalogues` 列表和 `Roomy.csproj` 的 `SatelliteResourceLanguages`，然后运行 `node tools/strings.mjs`。
3. 如果 Windows 报告的语言名与目录名不同（例如 `zh-CN` 对应 `zh-Hans`），在 `Loc.ResolveCulture` 中做映射。

`ROOMY_LANG=en` 可以覆盖默认语言，方便测试：

```bash
ROOMY_LANG=en dotnet run --project src/Roomy -- --demo
```

## 复数规则

`Loc.Plural` 实现了俄语（一/少/多）和中文/越南语（单一形式）；发布其他规则的语言前，需在此添加分支。英文和葡萄牙语使用一/多两种形式。
