# Patsnap Life Sciences Marketplace

The Patsnap Life Sciences Plugin provides 16 English skills for pharmaceutical R&D and business intelligence. The plugin ID is `patsnap-lifescience-plugin`, the marketplace ID is `patsnap-lifescience-plugins`, and the current version is `0.1.0`.

This branch, `release-en`, provides the English edition. The default branch, [`main`](https://github.com/patsnap/lifescience-plugin/tree/main), provides the Chinese edition. Both editions use the same plugin and marketplace IDs. Install one edition per client.

The plugin follows the structure of [patsnap/ip-plugin](https://github.com/patsnap/ip-plugin/tree/c2c872d555c720767112edfdeb9dad1e45140786). Skills come from the [patsnap/skills life-sciences directory](https://github.com/patsnap/skills/tree/38d0f0610dee33911a726f58889a3e234529667e/life-sciences).

## Directory structure

```text
.
├── .agents/plugins/marketplace.json          # Codex marketplace
├── .claude-plugin/marketplace.json           # Claude Code marketplace
├── .codebuddy-plugin/marketplace.json        # WorkBuddy / CodeBuddy marketplace
├── plugins/patsnap-lifescience/
│   ├── plugin.json                          # Agent Plugins 1.0 manifest
│   ├── mcp.json                             # Agent Plugins 1.0 MCP configuration
│   ├── .codex-plugin/plugin.json
│   ├── .claude-plugin/plugin.json
│   ├── .codebuddy-plugin/plugin.json
│   ├── .mcp.json                            # Client compatibility MCP configuration
│   └── skills/                              # English skills
└── SKILL_MAINTENANCE.md
```

## Skills

Skill IDs follow `patsnap-lifescience-<name>`. For target research, for example, use `patsnap-lifescience-target-intelligence`.

| Workflow | Name in the skill ID |
| --- | --- |
| Biomarker analysis | `biomarker-analysis` |
| Pharmaceutical catalyst tracking | `catalyst-events` |
| Clinical outcome analysis | `clinical-outcome-analysis` |
| Commercial performance and market analysis | `commercial-analysis` |
| Pharmaceutical company profiling | `company-profiling` |
| Pharmaceutical deal intelligence | `deal-intelligence` |
| Disease investigation | `disease-investigation` |
| Drug development pathways | `drug-development-pathway` |
| Epidemiology analysis | `epidemiology-analysis` |
| Human GWAS-based target research | `gwas-target-discovery` |
| Pharmaceutical patent intelligence | `patent-intelligence` |
| Pharmaceuticals exploration | `pharmaceuticals-exploration` |
| Pharmacovigilance | `pharmacovigilance` |
| Precision oncology | `precision-oncology` |
| Regulatory analysis | `regulatory-analysis` |
| Target intelligence | `target-intelligence` |

## Local installation

Run `git switch release-en` at the repository root, then follow the steps for your client. To add a marketplace from the desktop client, use the absolute path printed by `pwd`. If the client asks for a Git ref, enter `release-en`.

### Codex

Open **Plugins → Add → Add a marketplace**, add the repository, and install **Patsnap Life Sciences Plugin** from **Patsnap Life Sciences Marketplace**. You can also use the CLI.

```bash
codex plugin marketplace add "$(pwd)"
codex plugin add patsnap-lifescience-plugin@patsnap-lifescience-plugins
```

### Claude Code

```bash
claude plugin marketplace add "$(pwd)"
claude plugin install patsnap-lifescience-plugin@patsnap-lifescience-plugins --scope user
```

To load the plugin for a single local session, run `claude --plugin-dir "$(pwd)/plugins/patsnap-lifescience"`.

### WorkBuddy / CodeBuddy

Add the repository root to the WorkBuddy marketplace and install `patsnap-lifescience-plugin`. CodeBuddy Code also supports the CLI.

```bash
codebuddy plugin marketplace add "$(pwd)"
codebuddy plugin install patsnap-lifescience-plugin@patsnap-lifescience-plugins
```

## Connect Pharma Intelligence

Both MCP configurations point to `https://connect.patsnap.com/096456/logic-mcp`. After installation, follow the client prompt to sign in to Patsnap and authorize access. In Claude Code, use `/mcp` to see the connection status and start authorization. You can also add the API key URL supplied by the Patsnap Open Platform in the client's MCP settings. Keep credentials in the client configuration. [Pharma Intelligence service](https://open.patsnap.com/marketplace/mcp-servers/245f3ce8-79e4-4c2a-927c-e155c293f097)

After connecting, start a new session and use `patsnap-lifescience-pharmaceuticals-exploration` to look up a PD-1 drug. Check that the client calls `ls_entity_search` and returns a drug record and its source.

## Build a ZIP archive

From the repository root, build the English ZIP from the committed contents of `release-en`.

```bash
mkdir -p outputs/releases
archive="outputs/releases/patsnap-lifescience-0.1.0-en.zip"
git archive --format=zip --output="$archive" release-en:plugins/patsnap-lifescience &&
  unzip -tq "$archive"
```

The archive root contains the plugin manifests, the MCP configuration, and `skills/`. Upload it directly in clients that support plugin ZIP installation.

See the [skill maintenance guide](SKILL_MAINTENANCE.md) for updates and release checks.
