# 技能维护说明

## 更新技能

从 [patsnap/skills 的 life-sciences 目录](https://github.com/patsnap/skills/tree/main/life-sciences) 更新 `plugins/patsnap-lifescience/skills/`。技能目录、`name` 字段和技能间引用统一使用 `ls-` 前缀，不加语言后缀，保留其余原文及版权声明。若上游增加模板、参考资料或脚本，按技能目录原有路径随包分发。

`release-cn` 发布中文技能，`main` 发布同名英文技能。技能目录名应与 `SKILL.md` 的 `name` 一致。新增、重命名或删除工作流时，同时更新两个分支和各自的 README 技能列表。

## 清单与服务

- 插件根目录的 `plugin.json` 和 `mcp.json` 用于 Agent Plugins 1.0。三份兼容清单共享 `./skills/` 和 `./.mcp.json`。
- `mcp.json` 使用 `streamable-http`，`.mcp.json` 使用 `http`。两份配置均使用服务名 `patsnap-life-sciences`，并保持地址一致。凭据由客户端管理。
- 三份市场清单登记同一个插件 ID 和插件目录。两个分支共享插件 ID、市场 ID 和版本。`release-cn` 使用 CN MCP 地址，`main` 使用 US MCP 地址。发布时同步更新两条分支的四份插件清单、WorkBuddy / CodeBuddy 市场条目和 README 中的版本号。
- 发布时将 `.mcp.json` 和 `mcp.json` 中的 `X-Patsnap-Plugin-Id`、`X-Patsnap-Plugin-Version` 与插件清单的 `name`、`version` 保持一致。

## 构建 ZIP

在仓库根目录从 `release-cn` 的已提交内容构建中文版 ZIP。

```bash
mkdir -p outputs/releases
archive="outputs/releases/patsnap-lifescience-0.2.1-cn.zip"
git archive --format=zip --output="$archive" release-cn:plugins/patsnap-lifescience &&
  unzip -tq "$archive"
```

ZIP 根目录包含插件清单、MCP 配置和 `skills/`，可直接用于支持插件 ZIP 上传的客户端。

## 发布检查

```bash
claude plugin validate .claude-plugin/marketplace.json
claude plugin validate plugins/patsnap-lifescience/.claude-plugin/plugin.json
codebuddy plugin validate .codebuddy-plugin/marketplace.json
codebuddy plugin validate plugins/patsnap-lifescience/.codebuddy-plugin/plugin.json
```

在目标客户端添加市场，检查插件版本与技能列表。构建并校验 ZIP，再用已授权的 智慧芽生命科学 MCP验证一条药物查询。
