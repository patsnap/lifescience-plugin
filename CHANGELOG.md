# 更新日志

## 未发布

插件 ID 已从 `patsnap-lifescience-plugin` 改为 `patsnap-ls-plugin`。请在安装命令和脚本中使用新 ID。市场 ID 仍为 `patsnap-lifescience-plugins`。

## 0.2.1

MCP 请求头使用插件清单中的 ID `patsnap-lifescience-plugin` 和版本号 `0.2.1`。

## 0.2.0

中文版安装包已更新中国区 MCP 地址，版本号仍为 `0.2.0`。已安装旧包的用户请[重新下载中文版 ZIP](https://github.com/patsnap/lifescience-plugin/releases/download/v0.2.0-cn/patsnap-lifescience-0.2.0-cn.zip)并重新安装。如果手动配置过 MCP，请将地址改为 `https://connect.zhihuiya.com/096456/logic-mcp`。

从 0.2.0 起，13 个技能统一使用 `ls-` 前缀，去掉 `-zhcn` 后缀，与英文版同名。新版不再提供旧名称。已使用过带 `-zhcn` 后缀的 `ls-` 技能名时，直接去掉后缀即可。升级插件时，请按下表替换提示词和自动化任务中明确指定的技能名。插件 ID 和 MCP 工具名保持不变。

| 旧名称 | 新名称 |
|---|---|
| `patsnap-lifescience-biomarker-analysis-zhcn` | `ls-biomarker-analysis` |
| `patsnap-lifescience-catalyst-events-zhcn` | `ls-catalyst-events` |
| `patsnap-lifescience-clinical-outcome-analysis-zhcn` | `ls-clinical-outcome-analysis` |
| `patsnap-lifescience-company-profiling-zhcn` | `ls-company-profiling` |
| `patsnap-lifescience-deal-intelligence-zhcn` | `ls-deal-intelligence` |
| `patsnap-lifescience-disease-investigation-zhcn` | `ls-disease-investigation` |
| `patsnap-lifescience-drug-development-pathway-zhcn` | `ls-drug-development-pathway` |
| `patsnap-lifescience-patent-intelligence-zhcn` | `ls-patent-intelligence` |
| `patsnap-lifescience-pharmaceuticals-exploration-zhcn` | `ls-pharmaceuticals-exploration` |
| `patsnap-lifescience-regulatory-analysis-zhcn` | `ls-regulatory-analysis` |
| `patsnap-lifescience-sequence-report-zhcn` | `ls-sequence-report` |
| `patsnap-lifescience-structure-report-zhcn` | `ls-structure-report` |
| `patsnap-lifescience-target-intelligence-zhcn` | `ls-target-intelligence` |
