# 技能维护说明

## 同步上游

从 [patsnap/skills 的 life-sciences 目录](https://github.com/patsnap/skills/tree/main/life-sciences) 更新 `plugins/patsnap-lifescience/skills/`，并在 README 记录对应提交。保留技能原文、目录名称及版权声明。若上游增加模板、参考资料或脚本，按技能目录原有路径随包分发。

技能目录名应与 `SKILL.md` 的 `name` 一致。新增、重命名或删除工作流时，同时核对中英文变体和 README 技能列表。

## 清单与服务

- 插件根目录的 `plugin.json` 和 `mcp.json` 用于 Agent Plugins 1.0。三份兼容清单共享 `./skills/` 和 `./.mcp.json`。
- `mcp.json` 使用 `streamable-http`，`.mcp.json` 使用 `http`。两份配置保持 MCP 服务名称和地址一致，凭据由客户端管理。
- 三份市场清单登记同一个插件 ID 和插件目录。发布时同步更新四份插件清单、WorkBuddy / CodeBuddy 市场条目和 README 中的版本号。

## 发布检查

```bash
claude plugin validate .claude-plugin/marketplace.json
claude plugin validate plugins/patsnap-lifescience/.claude-plugin/plugin.json
codebuddy plugin validate .codebuddy-plugin/marketplace.json
codebuddy plugin validate plugins/patsnap-lifescience/.codebuddy-plugin/plugin.json
```

在目标客户端添加市场，检查插件版本与技能列表。按 README 构建 ZIP 并校验压缩包，再用已授权的 Pharma Intelligence 服务验证一条药物查询。
