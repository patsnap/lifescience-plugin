# Patsnap Life Sciences

Patsnap Life Sciences brings 17 research skills to biopharma R&D, strategy, business development, and intellectual property teams. Start with a drug, target, or company to compare pipelines, evaluate partnerships, and trace findings to trial records, publications, patents, and deal announcements.

## Core capabilities

- **Drug discovery and target evaluation** — Investigate mechanisms of action, assess target druggability, and track development milestones across indications.
- **Clinical and medical research** — Compare trial populations, endpoints, efficacy, and safety. Interpret findings in light of biomarker and epidemiological evidence.
- **Competitive and commercial intelligence** — Compare company pipelines, market performance, and licensing terms. Track events that could reshape the competitive landscape.
- **Patent and IP analysis** — Find patents linked to compounds or therapeutic sequences and review patent families, legal status, and estimated expiry dates.
- **Chemical structure and sequence analysis** — Find similar compounds, compare common substructures, predict ADMET properties, and align therapeutic antibody or protein sequences.
- **Regulatory affairs and drug safety** — Track approvals, label changes, and postmarketing safety signals across regions.

## Example questions

- Which oral small-molecule GLP-1 receptor agonists are in development worldwide? Compare them by company and development phase.
- How do the pivotal trial results for three HER2 ADCs compare? Which differences might reflect patient selection or trial design?
- Which drugs have Chinese biopharma companies licensed out over the past two years? List upfront payments, milestones, and territories for each deal.
- Which US patents are most relevant to osimertinib? Include legal status, estimated expiry dates, and supporting evidence.
- Which compounds are linked to this patent? Deduplicate them by InChIKey and list the associated drugs.

## Skills

| Workflow | Skill ID |
| --- | --- |
| Biomarker analysis | `patsnap-lifescience-biomarker-analysis` |
| Pharmaceutical catalyst tracking | `patsnap-lifescience-catalyst-events` |
| Clinical outcome analysis | `patsnap-lifescience-clinical-outcome-analysis` |
| Commercial performance and market analysis | `patsnap-lifescience-commercial-analysis` |
| Pharmaceutical company profiling | `patsnap-lifescience-company-profiling` |
| Pharmaceutical deal intelligence | `patsnap-lifescience-deal-intelligence` |
| Disease investigation | `patsnap-lifescience-disease-investigation` |
| Drug development pathways | `patsnap-lifescience-drug-development-pathway` |
| Epidemiology analysis | `patsnap-lifescience-epidemiology-analysis` |
| Pharmaceutical patent intelligence | `patsnap-lifescience-patent-intelligence` |
| Pharmaceuticals exploration | `patsnap-lifescience-pharmaceuticals-exploration` |
| Pharmacovigilance | `patsnap-lifescience-pharmacovigilance` |
| Precision oncology | `patsnap-lifescience-precision-oncology` |
| Regulatory analysis | `patsnap-lifescience-regulatory-analysis` |
| Target intelligence | `patsnap-lifescience-target-intelligence` |
| Chemical structure report | `patsnap-lifescience-structure-report` |
| Sequence report | `patsnap-lifescience-sequence-report` |

## Local installation

This branch, `release-en`, provides the English edition. The default branch, [`main`](https://github.com/patsnap/lifescience-plugin/tree/main), provides the Chinese edition. Both editions use the same plugin and marketplace IDs. Install one edition per client.

Version `0.1.1` uses plugin ID `patsnap-lifescience-plugin` and marketplace ID `patsnap-lifescience-plugins`.

Run `git switch release-en` at the repository root, then follow the steps for your client. To add a marketplace from the desktop client, use the absolute path printed by `pwd`. If the client asks for a Git ref, enter `release-en`.

### Codex

Open **Plugins → Add → Add a marketplace**, add the repository, and install **Patsnap Life Sciences** from **Patsnap Life Sciences Marketplace**. You can also use the CLI.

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

## Connect Patsnap Life Sciences MCP

The English edition connects to the US endpoint for Patsnap Life Sciences MCP. In your client, set the `patsnap-life-sciences` MCP URL to the API key connection URL from the Patsnap Open Platform. The URL format is `https://connect.patsnap.com/332d1f/logic-mcp?apikey=<YOUR_API_KEY>`. In Claude Code, use `/mcp` to check the connection status.

After connecting, start a new session and try “Use `patsnap-lifescience-pharmaceuticals-exploration` to look up the target of pembrolizumab and cite the data source.”

See the [skill maintenance guide](SKILL_MAINTENANCE.md) for maintenance and packaging.
