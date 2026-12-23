# 智慧芽生命科学仓库指南

本仓库通过 `patsnap-lifescience-plugins` 插件市场分发 `patsnap-lifescience-plugin`。客户端清单、MCP 配置和技能都在 `plugins/patsnap-lifescience/` 下。

## 安装与验证

按照对应语言版本的[客户端安装说明](README.md#本地安装)启用插件，在客户端连接 `patsnap-life-sciences`。凭据交由客户端管理，不要在对话中索取令牌或 API Key。

新建会话，检查所需技能是否可用。要[验证数据访问](README.md#验证数据访问)，请使用 README 中的公开示例并报告实际结果。仅看到技能列表还不能确认数据访问正常。

## 选择技能

查询单条记录时，使用对应的只读 MCP 工具。开展分析时，先查阅[技能列表](README.md#技能列表)，阅读所选技能的 `SKILL.md`，遵循其中的证据要求和用户确认步骤。

- 评估靶点用 `ls-target-intelligence`，调研单个药物用 `ls-pharmaceuticals-exploration`。
- 比较临床试验结果用 `ls-clinical-outcome-analysis`，研究生物标志物证据用 `ls-biomarker-analysis`。
- 查看企业管线用 `ls-company-profiling`，分析授权交易条款用 `ls-deal-intelligence`。

引用实际核对过的记录，区分原始结果、计算值、预测值和分析判断。调用失败时，说明失败步骤、脱敏后的错误、缺失的证据及恢复方法。只有查询成功且未返回匹配记录时，才能报告零命中。

排查问题时使用公开或模拟数据。示例、日志和提交中不得包含患者身份信息、保密结构、未公开序列或非公开交易条款。安全问题按 [SECURITY.md](SECURITY.md) 私下反馈。

## 维护中英文版本

修改前阅读[技能维护说明](SKILL_MAINTENANCE.md)和相关文件。`main` 使用英文，`release-cn` 使用中文。同步通用改动时，保持工作流条件、证据标准和确认步骤一致。

- 两版技能目录均以 `ls-` 开头，与各自的 `name` 字段一致，两版共用同一技能 ID。改名时检查交叉引用、示例和[迁移说明](CHANGELOG.md)。
- 保留各地区的服务地址。两份 MCP 配置中的插件 ID 和版本号要与插件清单一致，发布时核对各客户端清单和市场条目。
- 保留无关改动。运行 `git diff --check` 和与改动相关的检查。文档改动需核对路径、锚点和示例。分别说明打包、安装和实际数据调用的验证情况。
