# 智慧芽生命科学插件市场

智慧芽生命科学专家套件提供 16 个中文医药研发和商业情报技能。插件 ID 为 `patsnap-lifescience-plugin`，市场 ID 为 `patsnap-lifescience-plugins`，当前版本为 `0.1.0`。

默认分支 `main` 提供中文版。[`release-en` 分支](https://github.com/patsnap/lifescience-plugin/tree/release-en)提供英文版。两版使用同一插件和市场 ID，在同一个客户端选择一个语言版本安装。

插件结构参照 [patsnap/ip-plugin](https://github.com/patsnap/ip-plugin/tree/c2c872d555c720767112edfdeb9dad1e45140786)。技能来自 [patsnap/skills 的 life-sciences 目录](https://github.com/patsnap/skills/tree/38d0f0610dee33911a726f58889a3e234529667e/life-sciences)。

## 目录结构

```text
.
├── .agents/plugins/marketplace.json          # Codex 市场
├── .claude-plugin/marketplace.json           # Claude Code 市场
├── .codebuddy-plugin/marketplace.json        # WorkBuddy / CodeBuddy 市场
├── plugins/patsnap-lifescience/
│   ├── plugin.json                          # Agent Plugins 1.0 清单
│   ├── mcp.json                             # Agent Plugins 1.0 MCP 配置
│   ├── .codex-plugin/plugin.json
│   ├── .claude-plugin/plugin.json
│   ├── .codebuddy-plugin/plugin.json
│   ├── .mcp.json                            # 客户端兼容 MCP 配置
│   └── skills/                              # 中文技能
└── SKILL_MAINTENANCE.md
```

## 技能

技能 ID 采用 `patsnap-lifescience-<名称>-zhcn`。例如，可以指定 `patsnap-lifescience-target-intelligence-zhcn` 调查靶点。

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
| 基于人类 GWAS 的靶点研究 | `gwas-target-discovery` |
| 医药专利情报 | `patent-intelligence` |
| 药物信息调研 | `pharmaceuticals-exploration` |
| 药物警戒 | `pharmacovigilance` |
| 精准肿瘤学 | `precision-oncology` |
| 药品监管分析 | `regulatory-analysis` |
| 靶点情报 | `target-intelligence` |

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

本地调试时，可以用 `claude --plugin-dir "$(pwd)/plugins/patsnap-lifescience"` 在当前会话直接加载。

### WorkBuddy / CodeBuddy

在 WorkBuddy 的插件市场中添加仓库根目录，然后安装 `patsnap-lifescience-plugin`。CodeBuddy Code 也可使用 CLI。

```bash
codebuddy plugin marketplace add "$(pwd)"
codebuddy plugin install patsnap-lifescience-plugin@patsnap-lifescience-plugins
```

## 连接 Pharma Intelligence

两个 MCP 清单均指向 `https://connect.patsnap.com/096456/logic-mcp`。安装后按客户端提示登录并授权 Patsnap，Claude Code 可通过 `/mcp` 检查连接并启动鉴权。客户端也可通过自身的 MCP 设置，添加 Patsnap 开放平台提供的带 API Key 的地址。将凭据保存在客户端配置中。 [Pharma Intelligence 服务页](https://open.patsnap.com/marketplace/mcp-servers/245f3ce8-79e4-4c2a-927c-e155c293f097)

连接成功后，在新会话中指定 `patsnap-lifescience-pharmaceuticals-exploration-zhcn`，查询 PD-1 相关药物，检查客户端是否调用 `ls_entity_search` 并返回药物记录和来源。

## 构建 ZIP

在仓库根目录从 `main` 的已提交内容构建中文版 ZIP。

```bash
mkdir -p outputs/releases
archive="outputs/releases/patsnap-lifescience-0.1.0-cn.zip"
git archive --format=zip --output="$archive" main:plugins/patsnap-lifescience &&
  unzip -tq "$archive"
```

ZIP 根目录包含插件清单、MCP 配置和 `skills/`，可直接用于支持插件 ZIP 上传的客户端。

后续同步与发布流程见 [技能维护说明](SKILL_MAINTENANCE.md)。
