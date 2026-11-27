# Patsnap Life Sciences Marketplace

The Patsnap Life Sciences Plugin provides 16 English skills for pharmaceutical R&D and business intelligence. The plugin ID is `patsnap-lifescience-plugin`, the marketplace ID is `patsnap-lifescience-plugins`, and the current version is `0.1.0`.

This branch, `release-en`, provides the English edition. The default branch, [`main`](https://github.com/patsnap/lifescience-plugin/tree/main), provides the Chinese edition. Both editions use the same plugin and marketplace IDs. Install one edition per client.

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

After installation, follow the client prompt to sign in to Patsnap and authorize access. In Claude Code, use `/mcp` to see the connection status and start authorization. You can also add the API key URL supplied by the Patsnap Open Platform in the client's MCP settings. Keep credentials in the client configuration. [Pharma Intelligence service](https://open.patsnap.com/marketplace/mcp-servers/245f3ce8-79e4-4c2a-927c-e155c293f097)

After connecting, start a new session and try “Use `patsnap-lifescience-pharmaceuticals-exploration` to look up the target of pembrolizumab and cite the data source.”

See the [skill maintenance guide](SKILL_MAINTENANCE.md) for maintenance and packaging.
