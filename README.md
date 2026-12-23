# 智慧芽生命科学

智慧芽生命科学为生物医药研发、战略规划、商务拓展（BD）和知识产权团队提供 13 个研究与分析技能。你可以从药物、靶点或企业出发，比较在研项目，评估合作机会，并追溯到临床试验、论文、专利和交易公告等原始证据。

## 核心能力

- **药物研发与靶点评估**　研究作用机制、靶点成药性和疾病治疗格局，梳理药物研发里程碑。
- **临床与医学研究**　比较临床试验的入组人群、终点、疗效和安全性，结合生物标志物分层解读结果。
- **竞争情报与授权交易**　对比企业管线、合作伙伴和授权交易条款，跟踪可能影响竞争格局的关键事件。
- **专利与知识产权分析**　按化合物或药物相关序列查找专利，核对专利家族、法律状态和预计到期时间。
- **化学结构与生物序列分析**　检索相似化合物、比较共有子结构、预测 ADMET 性质，并比对治疗性抗体或蛋白序列。
- **药品监管分析**　跟踪各地区的药品审批进展，核对获批适应症和标签变更。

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
| 医药企业画像 | `patsnap-lifescience-company-profiling-zhcn` |
| 医药交易分析 | `patsnap-lifescience-deal-intelligence-zhcn` |
| 疾病调研 | `patsnap-lifescience-disease-investigation-zhcn` |
| 药物研发路径分析 | `patsnap-lifescience-drug-development-pathway-zhcn` |
| 医药专利情报 | `patsnap-lifescience-patent-intelligence-zhcn` |
| 药物信息调研 | `patsnap-lifescience-pharmaceuticals-exploration-zhcn` |
| 药品监管分析 | `patsnap-lifescience-regulatory-analysis-zhcn` |
| 靶点情报 | `patsnap-lifescience-target-intelligence-zhcn` |
| 化学结构分析报告 | `patsnap-lifescience-structure-report-zhcn` |
| 序列分析报告 | `patsnap-lifescience-sequence-report-zhcn` |

## 本地安装

`release-cn` 分支提供中文版。默认分支[`main`](https://github.com/patsnap/lifescience-plugin/tree/main)提供英文版。两版使用同一插件和市场 ID，在同一个客户端选择一个语言版本安装。

当前版本为 `0.1.1`。插件 ID 为 `patsnap-lifescience-plugin`，市场 ID 为 `patsnap-lifescience-plugins`。

在仓库根目录执行 `git switch release-cn`，再运行下列对应客户端的命令。桌面客户端添加市场时，使用 `pwd` 输出的绝对路径作为来源。若客户端要求填写 Git ref，使用 `release-cn`。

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

中文版已预置中国区服务 `patsnap-life-sciences`，地址为 `https://connect.zhihuiya.com/332d1f/logic-mcp`。

1. 在客户端的 MCP 设置中选择 `patsnap-life-sciences`。如果之前手动配置过该服务，请确认地址与上方一致，并移除旧地址中的查询参数。
2. 如果客户端提供 OAuth 登录入口，按提示在浏览器中登录智慧芽账号并授予只读权限。
3. 返回客户端确认服务已连接。在 Claude Code 中可使用 `/mcp` 查看连接状态。

如果服务未连接且没有 OAuth 登录入口，请向管理员确认中国区服务是否已启用 OAuth。

### 验证数据访问

新建会话并发送以下问题。

> 请使用 `patsnap-lifescience-pharmaceuticals-exploration-zhcn` 查询帕博利珠单抗的靶点和作用机制，并注明智慧芽药物记录 ID。

确认助手成功调用了智慧芽生命科学 MCP，且返回的药物记录包含帕博利珠单抗（Pembrolizumab）及其靶点 PD-1。

维护与打包说明见 [技能维护说明](SKILL_MAINTENANCE.md)。

## 许可证

本插件采用 [Apache License 2.0](LICENSE) 许可证。
