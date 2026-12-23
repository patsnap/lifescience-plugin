<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
  <img src="assets/logo-light.svg" alt="Patsnap" height="48">
</picture>

# Patsnap Life Sciences Plugin

### Search, compare, and analyze life sciences data with your AI assistant.

From quick drug lookups to in-depth competitive analysis, with traceable sources.

<b>180K+</b> drugs · <b>48K+</b> targets · <b>1.2M+</b> clinical trials and results

<p>
  <a href="#claude-code"><img src="https://img.shields.io/badge/Install_in-Claude_Code-D97757?style=for-the-badge&logo=claude&logoColor=white" alt="Install in Claude Code"></a>
  <a href="#codex"><img src="https://img.shields.io/badge/Install_in-Codex-1F2328?style=for-the-badge" alt="Install in Codex"></a>
</p>

[Overview](#overview) · [Installation](#installation) · [Examples](#examples) · [What's included](#whats-included) · [Support](#support) · [中文](https://github.com/patsnap/lifescience-plugin/tree/release-cn)

</div>

<a name="core-capabilities"></a>

## Overview

The Patsnap Life Sciences Plugin connects Claude Code, Codex, and other AI assistants to specialized data for drug discovery, clinical research, competitive intelligence, and patent analysis. Ask in plain language and get answers with sources.

- **25 [MCP tools](#mcp-tools)** retrieve and process data across drugs, targets, clinical trials, deals, publications, patents, chemical structures, and biological sequences.
- **13 [research skills](#research-skills)** guide your AI assistant through specialized workflows, from selecting the right tools to comparing evidence and verifying key findings.

| Research area | Search | Compare and analyze |
|-|-|-|
| <img src="https://api.iconify.design/lucide/target.svg?color=%230A5BFF&height=17" width="17" alt="" align="top"> **Drugs and targets** | Look up mechanisms, development stages, indications and related targets. | Assess target druggability and compare competing programs and modalities. |
| <img src="https://api.iconify.design/lucide/clipboard-list.svg?color=%230A5BFF&height=17" width="17" alt="" align="top"> **Clinical trials** | Find trial designs, eligibility, endpoints and results. | Compare efficacy and safety, and interpret results by biomarker subgroup. |
| <img src="https://api.iconify.design/lucide/handshake.svg?color=%230A5BFF&height=17" width="17" alt="" align="top"> **Companies and deals** | Look up company pipelines, partners and licensing terms. | Map the competitive landscape and benchmark similar deals. |
| <img src="https://api.iconify.design/lucide/file-search.svg?color=%230A5BFF&height=17" width="17" alt="" align="top"> **Drug patents** | Find related patents, patent families and legal status. | Analyze patent portfolios and estimated expiry dates. |
| <img src="https://api.iconify.design/lucide/flask-conical.svg?color=%230A5BFF&height=17" width="17" alt="" align="top"> **Chemical structures** | Search compounds by structure and find linked drugs. | Compare similar structures, find common substructures and predict ADMET properties. |
| <img src="https://api.iconify.design/lucide/dna.svg?color=%230A5BFF&height=17" width="17" alt="" align="top"> **Biological sequences** | Search antibody, protein and patent sequences. | Align sequences and review how they relate to drugs and patents. |
| <img src="https://api.iconify.design/lucide/shield-check.svg?color=%230A5BFF&height=17" width="17" alt="" align="top"> **Drug regulation** | Look up approvals, indications and drug labels. | Compare approval progress and label changes across regions. |

<a name="local-installation"></a>

## Installation

You need a Patsnap Open account. [Sign up for Patsnap Open](https://open.patsnap.com/?from=github). New accounts get 10,000 free credits for 14 days. Then install the plugin in your client and connect your account.

### Claude Code

Install directly from GitHub. You don't need to clone the repository.

```bash
claude plugin marketplace add patsnap/lifescience-plugin
claude plugin install patsnap-lifescience-plugin@patsnap-lifescience-plugins --scope user
```

<details>
<summary>Install from a local copy</summary>

Run `git switch main` at the repository root, then run the following commands.

```bash
claude plugin marketplace add "$(pwd)"
claude plugin install patsnap-lifescience-plugin@patsnap-lifescience-plugins --scope user
```

To load the plugin for a single local session, run `claude --plugin-dir "$(pwd)/plugins/patsnap-lifescience"`.

</details>

### Codex

Works in the Codex app, the Codex CLI, and Codex mode in the ChatGPT desktop app. You don't need to clone the repository.

**In the app:** open **Plugins → Add → Add a marketplace**. Enter `patsnap/lifescience-plugin` as the source and `main` as the Git ref. Then install **Patsnap Life Sciences** from **Patsnap Life Sciences Marketplace**.

**In the terminal:**

```bash
codex plugin marketplace add patsnap/lifescience-plugin --ref main
codex plugin add patsnap-lifescience-plugin@patsnap-lifescience-plugins
```

<details>
<summary>Install from a local copy</summary>

Run `git switch main` at the repository root, then follow the steps for your client. To add a marketplace from the desktop client, use the absolute path printed by `pwd`. If the client asks for a Git ref, enter `main`.

Open **Plugins → Add → Add a marketplace**, add the repository, and install **Patsnap Life Sciences** from **Patsnap Life Sciences Marketplace**. You can also use the CLI.

```bash
codex plugin marketplace add "$(pwd)"
codex plugin add patsnap-lifescience-plugin@patsnap-lifescience-plugins
```

</details>

### Claude and ChatGPT

In Claude on the web or desktop, or ChatGPT on the web, connect the MCP server to use the 25 data tools. This option doesn't include the 13 research skills. To use them, install the plugin in Claude Code or Codex.

```text
https://connect.patsnap.com/332d1f/logic-mcp
```

- **Claude:** on an individual plan, open **Connectors**, choose **+ Add → Add custom connector**, and enter the URL above. Select **Connect** and sign in to Patsnap. On Team or Enterprise plans, ask an authorized administrator to add the connector first. See [Claude's guide](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).
- **ChatGPT:** open **Plugins**, select **+ → Add custom MCP server**, enter the URL above, and choose OAuth. Availability depends on your plan and workspace permissions. See [OpenAI's guide](https://help.openai.com/en/articles/12584461-developer-mode-and-mcp-apps-in-chatgpt).

### WorkBuddy / CodeBuddy

Clone the repository and run `git switch main` at its root. Add the repository root to the WorkBuddy marketplace and install `patsnap-lifescience-plugin`. CodeBuddy Code also supports the CLI.

```bash
codebuddy plugin marketplace add "$(pwd)"
codebuddy plugin install patsnap-lifescience-plugin@patsnap-lifescience-plugins
```

<a name="connect-patsnap-life-sciences-mcp"></a>

### Connect your account

If you installed the plugin, follow these steps. The English edition includes the US MCP server `patsnap-life-sciences` at `https://connect.patsnap.com/332d1f/logic-mcp`.

1. Select `patsnap-life-sciences` in your client's MCP settings. If you previously configured the server manually, use the URL above without any query parameters.
2. Start OAuth sign-in. In your browser, sign in to Patsnap and approve read-only access (`mcp:read`).
3. Return to your client and confirm that the server is connected. In Claude Code, use `/mcp` to check the connection status.

<a name="verify-data-access"></a>

### Check that it works

Start a new session and try this prompt.

> Use `ls-pharmaceuticals-exploration` to look up pembrolizumab's target and mechanism of action. Include the Patsnap drug record ID.

Check that the assistant successfully called Patsnap Life Sciences MCP and that the returned drug record identifies PD-1 as the target of pembrolizumab.

<details>
<summary>Language editions, version and plugin IDs</summary>

The default branch, `main`, provides the English edition. For the Chinese edition, use [`release-cn`](https://github.com/patsnap/lifescience-plugin/tree/release-cn). Both editions use the same plugin and marketplace IDs. Install one edition per client.

Version `0.2.0` uses plugin ID `patsnap-lifescience-plugin` and marketplace ID `patsnap-lifescience-plugins`.

Upgrading to 0.2.0? Update skill names in prompts and automations using the [migration table](CHANGELOG.md).

</details>

<a name="example-questions"></a>

## Examples

Start with a simple question or explore a complete research workflow. The examples below range from individual drug lookups to clinical and competitive analyses.

### Quick queries

- **Look up a drug:** What is osimertinib, and how does it work?
- **Track development:** Which drugs targeting KRAS G12D are in development worldwide, and what stage is each at?
- **Compare evidence:** Compare the pivotal trial results of Enhertu, Kadcyla and trastuzumab duocarmazine in previously treated HER2-positive metastatic breast cancer.
- **Profile a company:** Which Moderna programs are approved or in Phase 3, and who are the partners behind them?

### Research workflows

The summaries below highlight selected findings and limitations. They omit the recommendations requested in the prompts. The analyses were prepared on December 23, 2026 using the English skill files and Patsnap data. Key figures were checked against public sources. The workflows ran directly from the skill files, outside an installed plugin. Your results may differ.

#### Drug target research: Lipoprotein(a)

> Our portfolio committee meets Thursday on whether to start an Lp(a)-lowering programme. Write a short target assessment memo: the case for the target, who is already in the clinic and how their approaches differ, what the recent Phase 3 outcome means, where there is still room, and your go / no-go view.

<p align="center">
  <a href="assets/example-target.png"><img src="assets/example-target.png" alt="Lp(a) report summary: four Phase 3 drugs, and pelacarsen results showing lower Lp(a) but similar cardiovascular event rates" width="880"></a>
</p>

At 12 months, Lp(a) levels were lower with pelacarsen (64.4 vs 233.4 nmol/L with placebo). Over a median follow-up of 4.7 years, major cardiovascular event rates were similar (12.3% vs 12.1%). Three other Phase 3 programs are still running, so whether lowering Lp(a) prevents events remains unproven.

<details>
<summary>Skill, tools and sources</summary>

- Skill: `ls-target-intelligence`
- Tools: `ls_entity_fetch`, `ls_entity_search`, `ls_evidence_by_entity_search`, `ls_evidence_fetch`, `ls_paper_search`, `ls_web_search`
- Sources: [NEJM abstract](https://pubmed.ncbi.nlm.nih.gov/43001734/) · [Pelacarsen trial](https://clinicaltrials.gov/study/NCT04023552) · [Olpasiran trial](https://clinicaltrials.gov/study/NCT05581303) · [Lepodisiran trial](https://clinicaltrials.gov/study/NCT06292013) · [Muvalaplin trial](https://clinicaltrials.gov/study/NCT07157774)

</details>

#### Clinical trial comparison: Orforglipron vs. oral semaglutide

> We're designing a Phase 3 trial for an oral GLP-1 in type 2 diabetes. Build an evidence table comparing orforglipron and oral semaglutide: trial design, comparator, endpoints, efficacy and safety. Use head-to-head data where it exists, then tell us what it means for our comparator and endpoints.

<p align="center">
  <a href="assets/example-evidence.png"><img src="assets/example-evidence.png" alt="Oral GLP-1 report summary: ACHIEVE-3 trial design, HbA1c and weight reductions, and discontinuation due to adverse events" width="880"></a>
</p>

In the only head-to-head trial found, orforglipron lowered HbA1c and body weight more than oral semaglutide, but more patients stopped because of adverse events (9.7% vs 4.9%). The trial was open-label and not designed to compare safety.

<details>
<summary>Skill, tools and sources</summary>

- Skill: `ls-clinical-outcome-analysis`
- Tools: `ls_entity_search`, `ls_evidence_by_entity_search`, `ls_evidence_by_semantic_search`, `ls_evidence_fetch`, `ls_paper_search`, `ls_paper_vector_search`, `ls_web_search`
- Sources: [ACHIEVE-3 record](https://clinicaltrials.gov/study/NCT06045221) · [The Lancet abstract](https://pubmed.ncbi.nlm.nih.gov/41765029/) · [FDA label](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/220934s008lbl.pdf)

</details>

#### Competitive landscape and licensing: PD-1 x VEGF bispecific antibodies

> I'm meeting a biotech next week about its Phase 2 PD-1 x VEGF bispecific. We'd want rights outside China. Prepare a two-page partnering brief: who else is in this class and how far along, what similar deals were worth, the main risks, and what I should ask.

<p align="center">
  <a href="assets/example-partnering.png"><img src="assets/example-partnering.png" alt="PD-1 x VEGF report summary: four leading drugs and partners, upfront and total deal values, and the FDA concern about China data" width="880"></a>
</p>

Ivonescimab leads and is approved in China, but the FDA declined its first US application in November 2026, citing reliance on patients enrolled in China. A subsequent global Phase 3 readout showed improved progression-free survival. Overall survival showed only a favorable trend. The four licensing deals compared carry upfront payments of $500 million to $1.25 billion, and all were signed before the FDA decision.

<details>
<summary>Skill, tools and sources</summary>

- Skill: `ls-deal-intelligence`
- Tools: `ls_entity_fetch`, `ls_entity_search`, `ls_evidence_by_entity_search`, `ls_evidence_fetch`, `ls_paper_search`, `ls_web_search`
- Sources: [FDA letter](https://download.open.fda.gov/crl/CRL_BLA761524_20261113.pdf) · [HARMONi-3 results](https://www.biospace.com/press-releases/ivonescimab-plus-chemo-demonstrates-statistically-significant-clinically-meaningful-pfs-improvement-compared-to-pembrolizumab-plus-chemo-in-1l-squamous-nsclc-reducing-risk-of-disease-progression-or-death-by-30-improving-median-pfs-by-4-0-months) · [Pfizer deal](https://s206.q4cdn.com/795948973/files/doc_news/Pfizer-Enters-into-Exclusive-Licensing-Agreement-with-3SBio-2025.pdf) · [AbbVie deal](https://news.abbvie.com/2026-01-12-AbbVie-and-RemeGen-Announce-Exclusive-Licensing-Agreement-to-Develop-A-Novel-Bispecific-Antibody-for-Advanced-Solid-Tumors) · [Merck deal](https://www.msd.com/news/msd-closes-exclusive-global-license-agreement-for-lm-299-an-investigational-anti-pd-1-vegf-bispecific-antibody/) · [Summit filing](https://www.sec.gov/Archives/edgar/data/1599298/000159929824000031/smmt-20231231.htm)

</details>

## What's included

The examples above use two parts of the plugin together: MCP tools retrieve the data, and research skills guide the analysis. You can also connect the MCP server on its own and direct the analysis yourself.

| | MCP server | Plugin |
|-|:-:|:-:|
| 25 data tools | ✓ | ✓ |
| 13 research skills | — | ✓ |
| Built-in research workflows and evidence checks | — | ✓ |

### MCP tools

<details>
<summary><b>See all 25 tools</b></summary>

| Data | Tool | What it does |
|-|-|-|
| **Drugs, targets and companies** (5) | `ls_entity_search` | Search drugs with filters, or group the matches by target, disease or company. |
|  | `ls_entity_fetch` | Get the full record of a drug, target, disease or company by name or ID. |
|  | `ls_organization_pipeline_fetch` | Get a company's drug pipeline with targets, indications and development status by country. |
|  | `ls_drug_milestone_fetch` | Get a drug's development timeline, such as IND filings, phase transitions and approvals. |
|  | `ls_ner_nor_normalize` | Identify drugs, targets, diseases, companies, patent numbers and trial numbers in text, and return standard names. |
| **Clinical and business evidence** (3) | `ls_evidence_by_entity_search` | Search clinical trials, trial results, deals, financing, news or translational medicine records with structured filters. Searches one source per call. |
|  | `ls_evidence_by_semantic_search` | Search clinical trials, guidelines, epidemiology, FDA labels or financial reports with a natural-language query. Searches one source per call. |
|  | `ls_evidence_fetch` | Get the full record of a trial, trial result, deal, news item or translational medicine record. |
| **Papers** (3) | `ls_paper_search` | Search papers by drug, target, disease, organization, journal, author or year. |
|  | `ls_paper_vector_search` | Search papers with a natural-language query and return the relevant passages. |
|  | `ls_paper_fetch` | Get bibliographic details of papers by ID. |
| **Patents** (3) | `ls_patent_search` | Search global patents by drug, target, disease, applicant, structure, sequence, legal status and other filters. |
|  | `ls_patent_vector_search` | Search life sciences patents with a natural-language query and return the most relevant passages. |
|  | `ls_patent_fetch` | Get patent details by patent ID or publication number. |
| **Chemical structures** (5) | `ls_structure_search` | Search compounds by exact or similar structure, using SMILES. |
|  | `ls_structure_fetch` | Get compound names, formulas and SMILES for up to 100 InChIKeys. |
|  | `ls_patent_structure_fetch` | List the chemical structures associated with a patent. |
|  | `ls_admet_predict` | Predict ADMET properties for up to 100 molecules supplied as SMILES. |
|  | `ls_chemical_mcs_analyze` | Find common substructures and frequent fragments in a set of molecules. |
| **Biological sequences** (5) | `ls_sequence_search` | Search protein or nucleotide sequences by sequence, degenerate sequence or modification. Starts a search job and returns its results in pages. |
|  | `ls_sequence_fetch` | Get sequence records by sequence number, including length, type, organism and sequence text. |
|  | `ls_sequence_alignment` | Align nucleotide or protein sequences in pairs or as a group. |
|  | `ls_antibody_antigen_search` | Find antibodies for a target, with available heavy and light chain sequences and their sources. |
|  | `ls_patent_sequence_fetch` | List the sequences in a patent, with an option to show only the claimed ones. |
| **Web** (1) | `ls_web_search` | Search the web for current information and return a summary with source links. |

</details>

<a name="skills"></a>

### Research skills

To use a specific skill, include its ID in your prompt. IDs are listed below the table.

| Research skill | What it does |
|-|-|
| [Biomarker analysis](plugins/patsnap-lifescience/skills/ls-biomarker-analysis/SKILL.md) | Review a biomarker's prevalence, testing methods, companion diagnostics and clinical evidence. |
| [Pharmaceutical catalyst tracking](plugins/patsnap-lifescience/skills/ls-catalyst-events/SKILL.md) | Track upcoming trial readouts, PDUFA dates, filings and conference presentations. |
| [Clinical outcome analysis](plugins/patsnap-lifescience/skills/ls-clinical-outcome-analysis/SKILL.md) | Compare efficacy, safety and subgroup results across clinical trials. |
| [Pharmaceutical company profiling](plugins/patsnap-lifescience/skills/ls-company-profiling/SKILL.md) | Profile a company's pipeline, platforms, partnerships and competitive position. |
| [Pharmaceutical deal intelligence](plugins/patsnap-lifescience/skills/ls-deal-intelligence/SKILL.md) | Compare licensing and M&A deals, including upfront payments, milestones and structure. |
| [Disease investigation](plugins/patsnap-lifescience/skills/ls-disease-investigation/SKILL.md) | Review a disease's mechanisms, standard of care, emerging therapies and unmet needs. |
| [Drug development pathways](plugins/patsnap-lifescience/skills/ls-drug-development-pathway/SKILL.md) | Build a timeline of a drug's trials, filings, approvals and partnerships. |
| [Pharmaceutical patent intelligence](plugins/patsnap-lifescience/skills/ls-patent-intelligence/SKILL.md) | Map drug patents, exclusivity, litigation and generic or biosimilar entry. |
| [Pharmaceuticals exploration](plugins/patsnap-lifescience/skills/ls-pharmaceuticals-exploration/SKILL.md) | Profile one drug's mechanism, PK, dosing, safety and key clinical data. |
| [Regulatory analysis](plugins/patsnap-lifescience/skills/ls-regulatory-analysis/SKILL.md) | Compare approval status, regulatory pathways, review timelines and labels by region. |
| [Target intelligence](plugins/patsnap-lifescience/skills/ls-target-intelligence/SKILL.md) | Assess a target's biology and druggability, and compare competing programs. |
| [Chemical structure report](plugins/patsnap-lifescience/skills/ls-structure-report/SKILL.md) | Find similar compounds, compare common fragments and predict ADMET properties. |
| [Sequence report](plugins/patsnap-lifescience/skills/ls-sequence-report/SKILL.md) | Search and align sequences, and find related drugs, patents and papers. |

<details>
<summary><b>Skill IDs</b></summary>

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

</details>

See the [skill maintenance guide](SKILL_MAINTENANCE.md) for maintenance and packaging.

## Data and limitations

- Patsnap's life sciences data covers 180K+ drugs, 48K+ targets and 1.2M+ clinical trials and results, with drug and clinical trial data updated daily.
- Your questions, search terms, sequences and structures are sent to Patsnap to run the search or prediction. Do not submit information that can identify a patient, or material under NDA.
- Available tools and credits depend on your plan.
- ADMET values are computational predictions. Results support professional research and are not medical, legal or investment advice.

## Support

[Help center](https://help.patsnap.com/hc/en-us) · [Report an issue](https://github.com/patsnap/lifescience-plugin/issues) · [Privacy policy](https://www.patsnap.com/legal/privacy-policy/) · [Terms of service](https://eureka.patsnap.com/terms-of-service/)

## License

This plugin is licensed under the [Apache License 2.0](LICENSE).
