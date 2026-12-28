# Skill maintenance

## Update skills

Update `plugins/patsnap-lifescience/skills/` from the [patsnap/skills life-sciences directory](https://github.com/patsnap/skills/tree/main/life-sciences). Use the `ls-` prefix for skill directories, the `name` field, and references to other skills. Preserve the remaining text and copyright notices. If an upstream skill adds templates, references, or scripts, package them at their original paths inside the skill directory.

`main` ships the English skills. `release-cn` ships the Chinese skills with the same names and no language suffix. A skill directory name must match the `name` in its `SKILL.md`. Keep each edition’s README consistent with its own skills and tools. Exclude structure and sequence reports when syncing skills to `main`.

## Manifests and MCP service

- The root `plugin.json` and `mcp.json` use Agent Plugins 1.0. The three compatibility manifests share `./skills/` and `./.mcp.json`.
- `mcp.json` uses the `streamable-http` transport and `.mcp.json` uses `http`. Both files use the service name `patsnap-life-sciences` and must point to the same URL. The client manages credentials.
- The marketplace manifests reference the same plugin ID and directory. Both branches share the plugin ID, marketplace ID, and version. `release-cn` uses the CN MCP endpoint and `main` uses the US MCP endpoint. Update the version in all four plugin manifests, the WorkBuddy / CodeBuddy marketplace entry, and the README on each branch.
- On release, match `X-Patsnap-Plugin-Id` and `X-Patsnap-Plugin-Version` in both MCP files to the plugin manifest’s `name` and `version`.

## Build a ZIP archive

From the repository root, build the English ZIP from the committed contents of `main`.

```bash
mkdir -p outputs/releases
archive="outputs/releases/patsnap-lifescience-0.2.1-en.zip"
git archive --format=zip --output="$archive" main:plugins/patsnap-lifescience &&
  unzip -tq "$archive"
```

The archive root contains the plugin manifests, the MCP configuration, and `skills/`. Upload it directly in clients that support plugin ZIP installation.

### OpenAI public submission

Update local `main` first. Run the [packaging script](scripts/package_openai.py) from the repository root with Git and Python 3.9 or later. It reads the committed English plugin from local `main`, ignores uncommitted plugin edits, and writes `outputs/releases/patsnap-lifescience-<version>-openai.zip`.

```bash
python3 scripts/package_openai.py
unzip -tq outputs/releases/patsnap-lifescience-0.2.1-openai.zip
```

The script generates `README.md` next to `plugin.json` in the ZIP, using the manifest's display name, privacy policy and support links. It writes the version's release notes to `extensions.com.openai.publication.release_notes`. For each new version, add an entry to `RELEASE_NOTES` in the script and review the README examples. Missing notes stop the build.

Only this ZIP omits the tracking headers and declares OAuth with dynamic client registration in both MCP files. It includes the Codex compatibility manifest and excludes Claude and CodeBuddy manifests. Continue using the original archive command for other channels.

The generic Agent Plugins 1.0.0 MCP schema rejects the server-level `extensions` field required by OpenAI. Validate the base transport separately and keep `extensions.com.openai.auth` in the upload ZIP. Check both copies against the provider metadata.

If the endpoint or headers change, review the [authorization server metadata](https://auth.patsnap.com/.well-known/oauth-authorization-server/mcp-auth) and [OpenAI submission requirements](https://developers.openai.com/plugins/deploy/submission) before updating the script. Verify the extracted ZIP in a fresh client and run the [public drug query](README.md#check-that-it-works). The Developer Portal still needs its own connection and review checks.

## Release checks

```bash
claude plugin validate .claude-plugin/marketplace.json
claude plugin validate plugins/patsnap-lifescience/.claude-plugin/plugin.json
codebuddy plugin validate .codebuddy-plugin/marketplace.json
codebuddy plugin validate plugins/patsnap-lifescience/.codebuddy-plugin/plugin.json
```

Add the marketplace in the target client and check the plugin version and skill list. Build and check the ZIP, then run one drug query through the authorized Patsnap Life Sciences MCP.
