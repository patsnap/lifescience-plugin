# 智慧芽生命科学

智慧芽生命科学为生物医药研发、战略规划、商务拓展（BD）和知识产权团队提供 17 个研究与分析技能。你可以从药物、靶点或企业出发，比较在研项目，评估合作机会，并追溯到临床试验、论文、专利和交易公告等原始证据。

## 核心能力

- **药物研发与靶点评估**　研究作用机制、靶点成药性和疾病治疗格局，梳理药物研发里程碑。
- **临床与医学研究**　比较临床试验的入组人群、终点、疗效和安全性，结合生物标志物和流行病学数据解读结果。
- **竞争情报与商业分析**　对比企业管线、市场表现和授权交易条款，跟踪可能影响竞争格局的关键事件。
- **专利与知识产权分析**　按化合物或药物相关序列查找专利，核对专利家族、法律状态和预计到期时间。
- **化学结构与生物序列分析**　检索相似化合物、比较共有子结构、预测 ADMET 性质，并比对治疗性抗体或蛋白序列。
- **监管与药物安全**　跟踪各地区的药品审批进展、标签变更和上市后安全性信号。

## 示例问题

- 全球有哪些口服小分子 GLP-1 受体激动剂在研？按研发阶段和企业比较竞争格局。
- 对比三款 HER2 ADC 的关键临床结果，指出哪些差异可能来自入组人群或试验设计。
- 过去两年，中国创新药企有哪些对外授权交易？分别列出首付款、里程碑付款和授权地区。
- 梳理奥希替尼在美国的核心专利，列出法律状态、预计到期时间和判断依据。
- 这份专利关联了哪些化合物？按 InChIKey 去重，并列出关联药物。

## 技能列表

| 功能 | 技能 ID |
| --- | --- |
| 生物标志物分析 | `patsnap-lifescience-biomarker-analysis-zhcn` |
| 医药催化事件追踪 | `patsnap-lifescience-catalyst-events-zhcn` |
| 临床结果分析 | `patsnap-lifescience-clinical-outcome-analysis-zhcn` |
| 商业表现与市场分析 | `patsnap-lifescience-commercial-analysis-zhcn` |
| 医药企业画像 | `patsnap-lifescience-company-profiling-zhcn` |
| 医药交易分析 | `patsnap-lifescience-deal-intelligence-zhcn` |
| 疾病调研 | `patsnap-lifescience-disease-investigation-zhcn` |
| 药物研发路径分析 | `patsnap-lifescience-drug-development-pathway-zhcn` |
| 流行病学分析 | `patsnap-lifescience-epidemiology-analysis-zhcn` |
| 医药专利情报 | `patsnap-lifescience-patent-intelligence-zhcn` |
| 药物信息调研 | `patsnap-lifescience-pharmaceuticals-exploration-zhcn` |
| 药物警戒 | `patsnap-lifescience-pharmacovigilance-zhcn` |
| 精准肿瘤学 | `patsnap-lifescience-precision-oncology-zhcn` |
| 药品监管分析 | `patsnap-lifescience-regulatory-analysis-zhcn` |
| 靶点情报 | `patsnap-lifescience-target-intelligence-zhcn` |
| 化学结构分析报告 | `patsnap-lifescience-structure-report-zhcn` |
| 序列分析报告 | `patsnap-lifescience-sequence-report-zhcn` |

## 本地安装

默认分支 `main` 提供中文版。[`release-en` 分支](https://github.com/patsnap/lifescience-plugin/tree/release-en)提供英文版。两版使用同一插件和市场 ID，在同一个客户端选择一个语言版本安装。

当前版本为 `0.1.1`。插件 ID 为 `patsnap-lifescience-plugin`，市场 ID 为 `patsnap-lifescience-plugins`。

在仓库根目录执行 `git switch main`，再运行下列对应客户端的命令。桌面客户端添加市场时，使用 `pwd` 输出的绝对路径作为来源。若客户端要求填写 Git ref，使用 `main`。

### Codex

在 **插件 → 添加 → 添加市场** 中添加仓库目录，然后从 **智慧芽生命科学插件市场** 安装 **智慧芽生命科学**。也可使用 CLI。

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
