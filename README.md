# 智慧芽生命科学插件市场

智慧芽生命科学专家套件提供 17 个中文医药研发和商业情报技能。插件 ID 为 `patsnap-lifescience-plugin`，市场 ID 为 `patsnap-lifescience-plugins`，当前版本为 `0.1.1`。

使用智慧芽生命科学 MCP 查询药物、靶点、疾病和机构，检索临床试验、专利、论文、交易及监管证据，并分析药物相关序列和小分子结构。 结构和语义检索可用于查找药物研发和商业证据。结构分析报告支持化合物匹配、共有片段比较和 ADMET 预测。序列分析报告支持在限定范围内比对序列、核查药物与专利证据。

默认分支 `main` 提供中文版。[`release-en` 分支](https://github.com/patsnap/lifescience-plugin/tree/release-en)提供英文版。两版使用同一插件和市场 ID，在同一个客户端选择一个语言版本安装。

## 技能

下表的技能 ID 采用 `patsnap-lifescience-<名称>-zhcn`。例如，可以指定 `patsnap-lifescience-target-intelligence-zhcn` 调查靶点。

| 功能 | ID 中的名称 |
| --- | --- |
| 生物标志物分析 | `biomarker-analysis` |
| 医药催化事件追踪 | `catalyst-events` |
| 临床结果分析 | `clinical-outcome-analysis` |
| 商业表现与市场分析 | `commercial-analysis` |
| 医药企业画像 | `company-profiling` |
| 医药交易分析 | `deal-intelligence` |
| 疾病调研 | `disease-investigation` |
| 药物研发路径分析 | `drug-development-pathway` |
| 流行病学分析 | `epidemiology-analysis` |
| 医药专利情报 | `patent-intelligence` |
| 药物信息调研 | `pharmaceuticals-exploration` |
| 药物警戒 | `pharmacovigilance` |
| 精准肿瘤学 | `precision-oncology` |
| 药品监管分析 | `regulatory-analysis` |
| 靶点情报 | `target-intelligence` |

化学结构分析报告使用 `lifescience-structure-report-zh`，序列分析报告使用 `lifescience-sequence-report-zh`。

## 本地安装

在仓库根目录执行 `git switch main`，再运行下列对应客户端的命令。桌面客户端添加市场时，使用 `pwd` 输出的绝对路径作为来源。若客户端要求填写 Git ref，使用 `main`。

### Codex

在 **插件 → 添加 → 添加市场** 中添加仓库目录，然后从 **智慧芽生命科学插件市场** 安装 **智慧芽生命科学专家套件**。也可使用 CLI。

```bash
codex plugin marketplace add "$(pwd)"
codex plugin add patsnap-lifescience-plugin@patsnap-lifescience-plugins
```

### Claude Code

```bash
claude plugin marketplace add "$(pwd)"
claude plugin install patsnap-lifescience-plugin@patsnap-lifescience-plugins --scope user
```

如需仅在当前会话使用插件，可用 `claude --plugin-dir "$(pwd)/plugins/patsnap-lifescience"` 直接加载。

### WorkBuddy / CodeBuddy

在 WorkBuddy 的插件市场中添加仓库根目录，然后安装 `patsnap-lifescience-plugin`。CodeBuddy Code 也可使用 CLI。

```bash
codebuddy plugin marketplace add "$(pwd)"
codebuddy plugin install patsnap-lifescience-plugin@patsnap-lifescience-plugins
```

## 连接智慧芽生命科学 MCP

中文版连接 CN 地区的智慧芽生命科学 MCP。将 Patsnap 开放平台提供的带 API Key 的连接地址填入客户端的 `patsnap-life-sciences` MCP 配置。地址格式为 `https://connect.zhihuiya.com/332d1f/logic-mcp?apikey=<YOUR_API_KEY>`。Claude Code 可通过 `/mcp` 查看连接状态。

连接后，在新会话中试试「使用 `patsnap-lifescience-pharmaceuticals-exploration-zhcn` 查询帕博利珠单抗的作用靶点，并给出数据来源。」

维护与打包说明见 [技能维护说明](SKILL_MAINTENANCE.md)。
