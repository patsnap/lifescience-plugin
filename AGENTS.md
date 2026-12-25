# Patsnap Life Sciences repository guide

This repository distributes the `patsnap-lifescience-plugin` plugin through the `patsnap-lifescience-plugins` marketplace. Its client manifests, MCP configuration and skills live in `plugins/patsnap-lifescience/`.

## Install and check access

Follow the [client installation steps](README.md#installation) for the selected edition. Enable the plugin and connect `patsnap-life-sciences` through the client. Keep credentials in the client. Never ask for tokens or API keys in chat.

In a new session, check that the requested skill is available. To [verify data access](README.md#check-that-it-works), use the public example in the README and report the actual result. Seeing a skill in the client does not establish data access.

## Choose a workflow

Use only the [MCP tools listed for this edition](README.md#mcp-tools), even if the server offers additional tools. For a single record, use the relevant read-only MCP tool. For an analysis, consult the [skill list](README.md#research-skills) and read the selected skill's `SKILL.md` before starting. Follow its evidence requirements and confirmation steps.

- Use `ls-target-intelligence` to assess a target and `ls-pharmaceuticals-exploration` to profile a drug.
- Use `ls-clinical-outcome-analysis` to compare trial results and `ls-biomarker-analysis` for biomarker evidence.
- Use `ls-company-profiling` for a company pipeline and `ls-deal-intelligence` for licensing terms.

Cite the records you checked. Separate reported outcomes from calculations, predictions and interpretation. If a call fails, identify the failed step, redact the error and explain what remains unknown and how to resume. Only report zero matches after a successful query.

Use public or synthetic examples for troubleshooting. Keep patient identifiers, confidential structures, unpublished sequences and private deal terms out of examples, logs and commits. Follow [SECURITY.md](SECURITY.md) for private reports.

## Maintain both editions

Read [Skill maintenance](SKILL_MAINTENANCE.md) and the affected files before editing. Keep English in `main` and Chinese in `release-cn`. Localize shared changes without altering workflow conditions, evidence standards or confirmation steps.

- Match each `ls-` directory to its skill's `name` in both editions. Keep IDs identical across languages. Check references, examples and [migration notes](CHANGELOG.md) when renaming skills.
- Preserve each region's endpoint. Keep both MCP files consistent with the plugin ID and version, and check all client manifests and marketplace entries when releasing.
- Preserve unrelated edits. Run `git diff --check` and the checks relevant to the change. For documentation, verify paths, anchors and examples. Report packaging, installation and live data checks separately.
