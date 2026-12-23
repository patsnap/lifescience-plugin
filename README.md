<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img src="assets/logo-light.svg" alt="Patsnap" height="48">
  </picture>
</p>

# Patsnap Life Sciences

Patsnap Life Sciences brings 13 research skills to biopharma R&D, strategy, business development, and intellectual property teams. Start with a drug, target, or company to compare pipelines, evaluate partnerships, and trace findings to trial records, publications, patents, and deal announcements.

## Core capabilities

- **Drug discovery and target evaluation** — Investigate mechanisms of action, assess target druggability, and track development milestones across indications.
- **Clinical and medical research** — Compare trial populations, endpoints, efficacy, and safety. Interpret outcomes by biomarker subgroup.
- **Competitive intelligence and licensing** — Compare company pipelines, partners, and licensing terms. Track events that could reshape the competitive landscape.
- **Patent and IP analysis** — Find patents linked to compounds or therapeutic sequences and review patent families, legal status, and estimated expiry dates.
- **Chemical structure and sequence analysis** — Find similar compounds, compare common substructures, predict ADMET properties, and align therapeutic antibody or protein sequences.
- **Regulatory analysis** — Track approvals, approved indications, and label changes across regions.

## Example questions

- Which oral small-molecule GLP-1 receptor agonists are in development worldwide? Compare them by company and development phase.
- How do the pivotal trial results for three HER2 ADCs compare? Which differences might reflect patient selection or trial design?
- Which drugs have Chinese biopharma companies licensed out over the past two years? List upfront payments, milestones, and territories for each deal.
- Which US patents are most relevant to osimertinib? Include legal status, estimated expiry dates, and supporting evidence.
- Which compounds are linked to this patent? Deduplicate them by InChIKey and list the associated drugs.

## Skills

| Workflow | Skill ID |
| --- | --- |
| Biomarker analysis | `ls-biomarker-analysis` |
| Pharmaceutical catalyst tracking | `ls-catalyst-events` |
| Clinical outcome analysis | `ls-clinical-outcome-analysis` |
| Pharmaceutical company profiling | `ls-company-profiling` |
| Pharmaceutical deal intelligence | `ls-deal-intelligence` |
| Disease investigation | `ls-disease-investigation` |
| Drug development pathways | `ls-drug-development-pathway` |
| Pharmaceutical patent intelligence | `ls-patent-intelligence` |
| Pharmaceuticals exploration | `ls-pharmaceuticals-exploration` |
| Regulatory analysis | `ls-regulatory-analysis` |
| Target intelligence | `ls-target-intelligence` |
| Chemical structure report | `ls-structure-report` |
| Sequence report | `ls-sequence-report` |

## Local installation

The default branch `main` provides the English edition. For the Chinese edition, use [`release-cn`](https://github.com/patsnap/lifescience-plugin/tree/release-cn). Both editions use the same plugin and marketplace IDs. Install one edition per client.

Version `0.2.0` uses plugin ID `patsnap-lifescience-plugin` and marketplace ID `patsnap-lifescience-plugins`.

Run `git switch main` at the repository root, then follow the steps for your client. To add a marketplace from the desktop client, use the absolute path printed by `pwd`. If the client asks for a Git ref, enter `main`.

Upgrading to 0.2.0? Update skill names in prompts and automations using the [migration table](CHANGELOG.md).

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

The English edition includes the US MCP server `patsnap-life-sciences` at `https://connect.patsnap.com/332d1f/logic-mcp`.

1. Select `patsnap-life-sciences` in your client's MCP settings. If you previously configured the server manually, use the URL above without any query parameters.
2. Start OAuth sign-in. In your browser, sign in to Patsnap and approve read-only access (`mcp:read`).
3. Return to your client and confirm that the server is connected. In Claude Code, use `/mcp` to check the connection status.

### Verify data access

Start a new session and try this prompt.

> Use `ls-pharmaceuticals-exploration` to look up pembrolizumab's target and mechanism of action. Include the Patsnap drug record ID.

Check that the assistant successfully called Patsnap Life Sciences MCP and that the returned drug record identifies PD-1 as the target of pembrolizumab.

See the [skill maintenance guide](SKILL_MAINTENANCE.md) for maintenance and packaging.

## License

This plugin is licensed under the [Apache License 2.0](LICENSE).
