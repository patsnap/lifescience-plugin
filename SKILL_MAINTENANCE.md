# Skill maintenance

## Sync with upstream

Update `plugins/patsnap-lifescience/skills/` from the [patsnap/skills life-sciences directory](https://github.com/patsnap/skills/tree/main/life-sciences) and record the upstream commit in the README. Preserve the skill text, directory names, and copyright notices. If an upstream skill adds templates, references, or scripts, package them at their original paths inside the skill directory.

`release-en` ships the upstream English skills. `main` ships the corresponding `-zhcn` skills. A skill directory name must match the `name` in its `SKILL.md`. When adding, renaming, or removing a workflow, update both branches and their README skill lists.

## Manifests and MCP service

- The root `plugin.json` and `mcp.json` use Agent Plugins 1.0. The three compatibility manifests share `./skills/` and `./.mcp.json`.
- `mcp.json` uses the `streamable-http` transport and `.mcp.json` uses `http`. Keep the service name and URL aligned across both files. The client manages credentials.
- The marketplace manifests reference the same plugin ID and directory. Both branches share the plugin ID, marketplace ID, version, and MCP configuration. Each branch has its own display names and descriptions. Update the version in all four plugin manifests, the WorkBuddy / CodeBuddy marketplace entry, and the README on each branch.

## Release checks

```bash
claude plugin validate .claude-plugin/marketplace.json
claude plugin validate plugins/patsnap-lifescience/.claude-plugin/plugin.json
codebuddy plugin validate .codebuddy-plugin/marketplace.json
codebuddy plugin validate plugins/patsnap-lifescience/.codebuddy-plugin/plugin.json
```

Add the marketplace in the target client and check the plugin version and skill list. Build and check the ZIP using the README instructions, then run one drug query through the authorized Pharma Intelligence service.
