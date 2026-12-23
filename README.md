<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
  <img src="assets/logo-light.svg" alt="智慧芽" height="48">
</picture>

# 智慧芽生命科学插件

### 在 AI 助手中检索、比较和分析生命科学数据

从快速查询药物到深入分析竞争格局，来源可追溯。

<b>18 万+</b> 药物 · <b>4.8 万+</b> 靶点 · <b>120 万+</b> 临床试验及结果

<p>
  <a href="#claude-code"><img src="https://img.shields.io/badge/安装到-Claude_Code-D97757?style=for-the-badge&logo=claude&logoColor=white" alt="安装到 Claude Code"></a>
  <a href="#codex"><img src="https://img.shields.io/badge/安装到-Codex-1F2328?style=for-the-badge" alt="安装到 Codex"></a>
</p>

[概览](#概览) · [安装](#安装) · [使用示例](#使用示例) · [包含内容](#包含内容) · [支持](#支持) · [English](https://github.com/patsnap/lifescience-plugin/tree/main)

</div>

<a name="核心能力"></a>

## 概览

智慧芽生命科学插件将 Claude Code、Codex 等 AI 助手与专业数据连接起来，用于药物研发、临床研究、竞争情报和专利分析。用日常语言提问，即可获得附带来源的回答。

- **25 个 [MCP 工具](#mcp-工具)**：检索和处理药物、靶点、临床试验、交易、论文、专利、化学结构和生物序列数据。
- **13 个[研究技能](#研究技能)**：指导 AI 助手完成专业分析，包括选择工具、比较证据和核查关键发现。

| 研究方向 | 查询与检索 | 比较与分析 |
|-|-|-|
| <img src="https://api.iconify.design/lucide/target.svg?color=%230A5BFF&height=17" width="17" alt="" align="top"> **药物与靶点** | 查询药物作用机制、研发阶段、适应症及相关靶点 | 评估靶点成药性，比较竞争管线和技术路线 |
| <img src="https://api.iconify.design/lucide/clipboard-list.svg?color=%230A5BFF&height=17" width="17" alt="" align="top"> **临床试验** | 查找试验设计、入组条件、终点和研究结果 | 比较疗效与安全性，解读生物标志物亚组结果 |
| <img src="https://api.iconify.design/lucide/handshake.svg?color=%230A5BFF&height=17" width="17" alt="" align="top"> **企业与交易** | 查询企业管线、合作伙伴和授权交易条款 | 分析竞争格局，比较同类交易 |
| <img src="https://api.iconify.design/lucide/file-search.svg?color=%230A5BFF&height=17" width="17" alt="" align="top"> **药物专利** | 检索相关专利、专利家族及法律状态 | 分析专利布局和预计到期时间 |
| <img src="https://api.iconify.design/lucide/flask-conical.svg?color=%230A5BFF&height=17" width="17" alt="" align="top"> **化学结构** | 按结构检索化合物及关联药物 | 比较相似结构，分析共有子结构，预测 ADMET 性质 |
| <img src="https://api.iconify.design/lucide/dna.svg?color=%230A5BFF&height=17" width="17" alt="" align="top"> **生物序列** | 检索抗体、蛋白质及专利中的序列 | 比对序列，分析序列与药物、专利的关联 |
| <img src="https://api.iconify.design/lucide/shield-check.svg?color=%230A5BFF&height=17" width="17" alt="" align="top"> **药品监管** | 查询上市批准、适应症及药品说明书 | 比较不同地区的审批进展和说明书变更 |

<a name="本地安装"></a>

## 安装

使用前需要智慧芽开放平台账号。[注册智慧芽开放平台](https://open.zhihuiya.com/?from=github)，新账号可获得 10,000 积分，有效期 14 天。注册后，在你使用的客户端中安装插件，再连接账号。

### Claude Code

直接从 GitHub 安装，无需克隆仓库。

```bash
claude plugin marketplace add "patsnap/lifescience-plugin#release-cn"
claude plugin install patsnap-lifescience-plugin@patsnap-lifescience-plugins --scope user
```

<details>
<summary>从本地仓库安装</summary>

在仓库根目录执行 `git switch release-cn`，再运行以下命令。

```bash
claude plugin marketplace add "$(pwd)"
claude plugin install patsnap-lifescience-plugin@patsnap-lifescience-plugins --scope user
```

如需仅在当前会话使用插件，可用 `claude --plugin-dir "$(pwd)/plugins/patsnap-lifescience"` 直接加载。

</details>

### Codex

适用于 Codex 应用、Codex CLI，以及 ChatGPT 桌面应用中的 Codex 模式。无需克隆仓库。

**在应用中安装：** 打开 **插件 → 添加 → 添加市场**，来源填写 `patsnap/lifescience-plugin`，Git ref 填写 `release-cn`，然后从 **智慧芽生命科学插件市场** 安装 **智慧芽生命科学**。

**在终端中安装：**

```bash
codex plugin marketplace add patsnap/lifescience-plugin --ref release-cn
codex plugin add patsnap-lifescience-plugin@patsnap-lifescience-plugins
```

<details>
<summary>从本地仓库安装</summary>

在仓库根目录执行 `git switch release-cn`，再运行下列对应客户端的命令。桌面客户端添加市场时，使用 `pwd` 输出的绝对路径作为来源。若客户端要求填写 Git ref，使用 `release-cn`。

在 **插件 → 添加 → 添加市场** 中添加仓库目录，然后从 **智慧芽生命科学插件市场** 安装 **智慧芽生命科学**。也可使用 CLI。

```bash
codex plugin marketplace add "$(pwd)"
codex plugin add patsnap-lifescience-plugin@patsnap-lifescience-plugins
```

</details>

### WorkBuddy / CodeBuddy

请先克隆仓库，并在仓库根目录执行 `git switch release-cn`。在 WorkBuddy 的插件市场中添加仓库根目录，然后安装 `patsnap-lifescience-plugin`。CodeBuddy Code 也可使用 CLI。

```bash
codebuddy plugin marketplace add "$(pwd)"
codebuddy plugin install patsnap-lifescience-plugin@patsnap-lifescience-plugins
```

<a name="连接智慧芽生命科学-mcp"></a>

### 连接账号

中文版已预置中国区服务 `patsnap-life-sciences`，地址为 `https://connect.zhihuiya.com/332d1f/logic-mcp`。

1. 在客户端的 MCP 设置中选择 `patsnap-life-sciences`。如果之前手动配置过该服务，请确认地址与上方一致，并移除旧地址中的查询参数。
2. 如果客户端提供 OAuth 登录入口，按提示在浏览器中登录智慧芽账号并授予只读权限。
3. 返回客户端确认服务已连接。在 Claude Code 中可使用 `/mcp` 查看连接状态。

如果服务未连接且没有 OAuth 登录入口，请向管理员确认中国区服务是否已启用 OAuth。

<a name="验证数据访问"></a>

### 验证安装

新建会话并发送以下问题。

> 请使用 `ls-pharmaceuticals-exploration` 查询帕博利珠单抗的靶点和作用机制，并注明智慧芽药物记录 ID。

确认助手成功调用了智慧芽生命科学 MCP，且返回的药物记录包含帕博利珠单抗（Pembrolizumab）及其靶点 PD-1。

<details>
<summary>语言版本、版本号与插件 ID</summary>

`release-cn` 分支提供中文版。默认分支 [`main`](https://github.com/patsnap/lifescience-plugin/tree/main) 提供英文版。两版使用同一插件和市场 ID，在同一个客户端选择一个语言版本安装。

当前版本为 `0.2.0`。插件 ID 为 `patsnap-lifescience-plugin`，市场 ID 为 `patsnap-lifescience-plugins`。

从旧版升级时，请按[技能名称对照表](CHANGELOG.md)更新提示词和自动化任务中的技能名。

</details>

<a name="示例问题"></a>

## 使用示例

可以从一个简单问题开始，也可以直接查看完整的研究案例。以下示例涵盖单个药物查询、临床比较和竞争分析。

### 简单查询

- **查询药物：** 奥希替尼是什么药？作用机制是什么？
- **了解研发进展：** 全球有哪些 KRAS G12D 在研药物？各处于什么研发阶段？
- **比较临床证据：** 对比 Enhertu、Kadcyla 和 trastuzumab duocarmazine 用于经治 HER2 阳性转移性乳腺癌的关键临床试验结果。
- **了解企业：** Moderna 有哪些项目已获批或处于三期？合作伙伴分别是谁？

### 完整研究

以下摘要仅展示部分发现和局限，省略了提问中要求的决策建议。2026 年 12 月 23 日，AI 助手直接按英文版技能文件查询智慧芽数据，完成以下三个案例。案例未通过已安装的插件运行，关键数字已与公开来源核对。提问为译文，重新运行的结果可能有所不同。

#### 药物靶点研究：脂蛋白(a)

> 本周四，研发项目组合委员会将讨论是否启动降低 Lp(a) 的药物研发项目。请写一份简短的靶点评估备忘录，说明选择这一靶点的依据、哪些团队已进入临床阶段、各自的技术路线有何不同、近期三期试验结果意味着什么，以及还有哪些机会。最后请给出是否立项的建议。

<p align="center">
  <a href="assets/example-target.png"><img src="assets/example-target.png" alt="Lp(a) 报告摘要：四款三期药物，以及 pelacarsen 降低 Lp(a) 但心血管事件发生率相近的试验结果" width="880"></a>
</p>

治疗 12 个月后，pelacarsen 组的 Lp(a) 水平低于安慰剂组（64.4 对 233.4 nmol/L）。中位随访时间为 4.7 年，两组主要不良心血管事件发生率相近（12.3% 对 12.1%）。另有三款药物的三期试验仍在进行，降低 Lp(a) 能否减少心血管事件尚未证实。

<details>
<summary>所用技能、工具与来源</summary>

- 技能：`ls-target-intelligence`
- 工具：`ls_entity_fetch`、`ls_entity_search`、`ls_evidence_by_entity_search`、`ls_evidence_fetch`、`ls_paper_search`、`ls_web_search`
- 来源：[NEJM 摘要](https://pubmed.ncbi.nlm.nih.gov/43001734/) · [Pelacarsen 试验](https://clinicaltrials.gov/study/NCT04023552) · [Olpasiran 试验](https://clinicaltrials.gov/study/NCT05581303) · [Lepodisiran 试验](https://clinicaltrials.gov/study/NCT06292013) · [Muvalaplin 试验](https://clinicaltrials.gov/study/NCT07157774)

</details>

#### 临床试验比较：orforglipron 与口服司美格鲁肽

> 我们正在为一款治疗 2 型糖尿病的口服 GLP-1 药物设计三期试验。请用证据表比较 orforglipron 和口服司美格鲁肽的试验设计、对照药、终点、疗效和安全性。优先采用头对头研究数据，并说明这些证据对我们选择对照药和设定终点有何启示。

<p align="center">
  <a href="assets/example-evidence.png"><img src="assets/example-evidence.png" alt="口服 GLP-1 报告摘要：ACHIEVE-3 试验设计、糖化血红蛋白和体重降幅，以及因不良事件停药比例" width="880"></a>
</p>

在检索到的唯一一项头对头试验中，orforglipron 的降糖和减重幅度大于口服司美格鲁肽，但因不良事件停药的比例更高（9.7% 对 4.9%）。该试验为开放标签，且并非为比较两药安全性而设计。

<details>
<summary>所用技能、工具与来源</summary>

- 技能：`ls-clinical-outcome-analysis`
- 工具：`ls_entity_search`、`ls_evidence_by_entity_search`、`ls_evidence_by_semantic_search`、`ls_evidence_fetch`、`ls_paper_search`、`ls_paper_vector_search`、`ls_web_search`
- 来源：[ACHIEVE-3 登记信息](https://clinicaltrials.gov/study/NCT06045221) · [《柳叶刀》摘要](https://pubmed.ncbi.nlm.nih.gov/41765029/) · [FDA 说明书](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/220934s008lbl.pdf)

</details>

#### 竞争格局与授权交易：PD-1 x VEGF 双特异性抗体

> 下周我要和一家生物技术公司洽谈其处于二期临床的 PD-1 x VEGF 双抗，我们希望获得中国以外地区的权益。请准备一份两页的合作简报，说明同类药物还有哪些企业在做、各自进展如何、类似交易的金额和主要风险，并列出我在会上应该问的问题。

<p align="center">
  <a href="assets/example-partnering.png"><img src="assets/example-partnering.png" alt="PD-1 x VEGF 报告摘要：四款主要药物及合作方、交易首付款与最高总额，以及 FDA 对中国数据的关注" width="880"></a>
</p>

Ivonescimab 进展领先，已在中国获批，但 FDA 于 2026 年 11 月未批准其首个美国上市申请，原因之一是数据主要来自中国入组患者。随后一项全球三期试验显示无进展生存期改善，总生存期仅显示有利趋势。所比较的四笔授权交易首付款为 5 亿至 12.5 亿美元，均在 FDA 作出决定之前签署。

<details>
<summary>所用技能、工具与来源</summary>

- 技能：`ls-deal-intelligence`
- 工具：`ls_entity_fetch`、`ls_entity_search`、`ls_evidence_by_entity_search`、`ls_evidence_fetch`、`ls_paper_search`、`ls_web_search`
- 来源：[FDA 信函](https://download.open.fda.gov/crl/CRL_BLA761524_20261113.pdf) · [HARMONi-3 结果](https://www.biospace.com/press-releases/ivonescimab-plus-chemo-demonstrates-statistically-significant-clinically-meaningful-pfs-improvement-compared-to-pembrolizumab-plus-chemo-in-1l-squamous-nsclc-reducing-risk-of-disease-progression-or-death-by-30-improving-median-pfs-by-4-0-months) · [辉瑞交易](https://s206.q4cdn.com/795948973/files/doc_news/Pfizer-Enters-into-Exclusive-Licensing-Agreement-with-3SBio-2025.pdf) · [艾伯维交易](https://news.abbvie.com/2026-01-12-AbbVie-and-RemeGen-Announce-Exclusive-Licensing-Agreement-to-Develop-A-Novel-Bispecific-Antibody-for-Advanced-Solid-Tumors) · [默沙东交易](https://www.msd.com/news/msd-closes-exclusive-global-license-agreement-for-lm-299-an-investigational-anti-pd-1-vegf-bispecific-antibody/) · [Summit 年报](https://www.sec.gov/Archives/edgar/data/1599298/000159929824000031/smmt-20231231.htm)

</details>

## 包含内容

上面的示例同时用到了插件的两个部分：MCP 工具负责获取数据，研究技能负责指导分析。你也可以只连接 MCP 服务，自行组织分析。

| | MCP 服务 | 插件 |
|-|:-:|:-:|
| 25 个数据工具 | ✓ | ✓ |
| 13 个研究技能 | — | ✓ |
| 预置研究流程与证据核查 | — | ✓ |

### MCP 工具

<details>
<summary><b>查看全部 25 个工具</b></summary>

| 数据 | 工具 | 作用 |
|-|-|-|
| **药物、靶点与企业** (5) | `ls_entity_search` | 按筛选条件检索药物，或把结果按靶点、疾病、企业归组。 |
|  | `ls_entity_fetch` | 按名称或 ID 取药物、靶点、疾病、企业的完整记录。 |
|  | `ls_organization_pipeline_fetch` | 取一家企业的管线，含靶点、适应症和各国研发状态。 |
|  | `ls_drug_milestone_fetch` | 取一款药物的研发时间线，如 IND 申报、阶段推进和获批。 |
|  | `ls_ner_nor_normalize` | 从文本中识别药物、靶点、疾病、企业、专利号和试验号，返回标准名称。 |
| **临床与商业证据** (3) | `ls_evidence_by_entity_search` | 用结构化条件检索临床试验、试验结果、交易、融资、新闻或转化医学记录，一次检索一类来源。 |
|  | `ls_evidence_by_semantic_search` | 用自然语言检索临床试验、指南、流行病学、FDA 标签或财报，一次检索一类来源。 |
|  | `ls_evidence_fetch` | 取临床试验、试验结果、交易、新闻或转化医学记录的完整内容。 |
| **论文** (3) | `ls_paper_search` | 按药物、靶点、疾病、机构、期刊、作者或年份检索论文。 |
|  | `ls_paper_vector_search` | 用自然语言检索论文，并返回相关段落。 |
|  | `ls_paper_fetch` | 按 ID 取论文的文献信息。 |
| **专利** (3) | `ls_patent_search` | 按药物、靶点、疾病、申请人、结构、序列、法律状态等条件检索全球专利。 |
|  | `ls_patent_vector_search` | 用自然语言检索生命科学专利，并返回最相关的段落。 |
|  | `ls_patent_fetch` | 按专利 ID 或公开号取专利详情。 |
| **化学结构** (5) | `ls_structure_search` | 用 SMILES 做化合物精确或相似结构检索。 |
|  | `ls_structure_fetch` | 按 InChIKey 批量取化合物名称、分子式和 SMILES，一次最多 100 个。 |
|  | `ls_patent_structure_fetch` | 列出一篇专利关联的化学结构。 |
|  | `ls_admet_predict` | 对以 SMILES 提交的分子预测 ADMET 性质，一次最多 100 个。 |
|  | `ls_chemical_mcs_analyze` | 在一组分子中找共有子结构和高频片段。 |
| **生物序列** (5) | `ls_sequence_search` | 按序列、简并序列或修饰检索蛋白或核酸序列。启动检索任务并分页返回结果。 |
|  | `ls_sequence_fetch` | 按序列编号取序列记录，含长度、类型、物种和序列本身。 |
|  | `ls_sequence_alignment` | 对核酸或蛋白序列做两两比对或多序列比对。 |
|  | `ls_antibody_antigen_search` | 查找针对某靶点的抗体，附重链、轻链序列及来源。 |
|  | `ls_patent_sequence_fetch` | 列出一篇专利中的序列，可只看权利要求中主张的那些。 |
| **公开信息** (1) | `ls_web_search` | 联网检索当前信息，返回摘要和来源链接。 |

</details>

<a name="技能列表"></a>

### 研究技能

想使用某个技能时，在提问中写明技能 ID。ID 见表格下方。

| 研究技能 | 作用 |
|-|-|
| [生物标志物分析](plugins/patsnap-lifescience/skills/ls-biomarker-analysis/SKILL.md) | 分析生物标志物的阳性率、检测方法、伴随诊断和临床证据 |
| [医药催化事件追踪](plugins/patsnap-lifescience/skills/ls-catalyst-events/SKILL.md) | 追踪即将公布的试验结果、PDUFA 日期、申报和学术会议 |
| [临床结果分析](plugins/patsnap-lifescience/skills/ls-clinical-outcome-analysis/SKILL.md) | 比较不同临床试验的疗效、安全性和亚组结果 |
| [医药企业画像](plugins/patsnap-lifescience/skills/ls-company-profiling/SKILL.md) | 梳理企业的研发管线、技术平台、合作伙伴和竞争地位 |
| [医药交易分析](plugins/patsnap-lifescience/skills/ls-deal-intelligence/SKILL.md) | 比较授权与并购交易的首付款、里程碑付款和交易结构 |
| [疾病调研](plugins/patsnap-lifescience/skills/ls-disease-investigation/SKILL.md) | 梳理疾病机制、标准治疗、新兴疗法和未满足需求 |
| [药物研发路径分析](plugins/patsnap-lifescience/skills/ls-drug-development-pathway/SKILL.md) | 按时间梳理药物的临床试验、申报、获批和合作 |
| [医药专利情报](plugins/patsnap-lifescience/skills/ls-patent-intelligence/SKILL.md) | 分析药物专利布局、独占期、诉讼及仿制药或生物类似药进入情况 |
| [药物信息调研](plugins/patsnap-lifescience/skills/ls-pharmaceuticals-exploration/SKILL.md) | 梳理单个药物的作用机制、药代动力学、用法用量、安全性和关键临床数据 |
| [药品监管分析](plugins/patsnap-lifescience/skills/ls-regulatory-analysis/SKILL.md) | 比较不同地区的审批状态、监管路径、审评时间和说明书 |
| [靶点情报](plugins/patsnap-lifescience/skills/ls-target-intelligence/SKILL.md) | 评估靶点生物学特征和成药性，比较竞争管线 |
| [化学结构分析报告](plugins/patsnap-lifescience/skills/ls-structure-report/SKILL.md) | 检索相似化合物，比较共有片段，预测 ADMET 性质 |
| [序列分析报告](plugins/patsnap-lifescience/skills/ls-sequence-report/SKILL.md) | 检索和比对序列，查找相关药物、专利和论文 |

<details>
<summary><b>查看技能 ID</b></summary>

| 功能 | 技能 ID |
| --- | --- |
| 生物标志物分析 | `ls-biomarker-analysis` |
| 医药催化事件追踪 | `ls-catalyst-events` |
| 临床结果分析 | `ls-clinical-outcome-analysis` |
| 医药企业画像 | `ls-company-profiling` |
| 医药交易分析 | `ls-deal-intelligence` |
| 疾病调研 | `ls-disease-investigation` |
| 药物研发路径分析 | `ls-drug-development-pathway` |
| 医药专利情报 | `ls-patent-intelligence` |
| 药物信息调研 | `ls-pharmaceuticals-exploration` |
| 药品监管分析 | `ls-regulatory-analysis` |
| 靶点情报 | `ls-target-intelligence` |
| 化学结构分析报告 | `ls-structure-report` |
| 序列分析报告 | `ls-sequence-report` |

</details>

维护与打包说明见 [技能维护说明](SKILL_MAINTENANCE.md)。

## 数据与使用边界

- 智慧芽生命科学数据覆盖 18 万+ 药物、4.8 万+ 靶点、120 万+ 临床试验和结果，其中药物和临床试验数据每日更新。
- 你的问题、检索词、序列和结构会发送到智慧芽，用于完成检索或预测。请勿提交可识别患者身份的信息或保密协议范围内的材料。
- 可用工具和积分取决于你的套餐。
- ADMET 数值为计算预测。结果用于支持专业研究，不构成医疗、法律或投资建议。

## 支持

[帮助中心](https://help.zhihuiya.com/help/) · [提交问题](https://github.com/patsnap/lifescience-plugin/issues) · [隐私政策](https://www.zhihuiya.com/legal/privacy) · [服务条款](https://www.zhihuiya.com/legal/terms)

## 许可证

本插件采用 [Apache License 2.0](LICENSE) 许可证。
