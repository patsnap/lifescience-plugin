"""Build the English OpenAI upload ZIP from committed main, without editing source."""

import io
import json
from pathlib import Path
import re
import subprocess
import tempfile
import zipfile


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = "plugins/patsnap-lifescience"
SERVER = "patsnap-life-sciences"
TRANSPORTS = {"mcp.json": "streamable-http", ".mcp.json": "http"}
DEMO_RECORDING_URL = (
    "https://stage-synapse-static.zhihuiya.com/static/plugin/"
    "Patsnap-Life-Sciences-Codex-CLI-full-review.mp4"
)
RELEASE_NOTES = {
    "0.2.1": (
        "Version 0.2.1 includes 11 research skills and 15 MCP tools for drug discovery, "
        "target assessment, clinical trial analysis, competitive intelligence, and licensing "
        "research. This release improves MCP connectivity, updates research workflows, "
        "and supports secure OAuth authentication."
    ),
}
# https://auth.patsnap.com/.well-known/oauth-authorization-server/mcp-auth
AUTH = {
    "type": "oauth",
    "client": {"mode": "dcr"},
    "authorizationUrl": "https://auth.patsnap.com/mcp-auth/oauth2/authorize",
    "tokenUrl": "https://auth.patsnap.com/mcp-auth/oauth2/token",
    "registrationUrl": "https://auth.patsnap.com/mcp-auth/connect/register",
    "baseScopes": ["mcp:read"],
}


def render_readme(interface):
    return f"""# {interface['displayName']}

Patsnap Life Sciences helps researchers and business development professionals explore drug pipelines, assess therapeutic targets, compare clinical trial results, and investigate licensing deals using Patsnap's life sciences data.

## Getting started

Sign in with your Patsnap account through OAuth. Data access and available credits depend on your subscription plan.

## Example prompts

- Which drugs targeting KRAS G12D are in development worldwide, and what stage is each at?
- Profile Moderna's pipeline, technology platforms, partnerships, and principal risks.

## Limitations

This plugin provides research information and does not offer personalized medical, legal, or investment advice. Do not submit confidential information or patient-identifiable data.

[Privacy Policy]({interface['privacyPolicyURL']}) · [Support]({interface['supportURL']})
"""


def configure(files):
    manifest = json.loads(files["plugin.json"])
    version = manifest["version"]
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
        raise ValueError("Expected a numeric release version")
    for path in ("plugin.json", ".codex-plugin/plugin.json"):
        data = json.loads(files[path])
        if data["name"] != manifest["name"] or data["version"] != version:
            raise ValueError(f"Inconsistent plugin identity in {path}")
        if any(section.get("apps") is not None for section in
               (data, data.get("extensions", {}).get("com.openai", {}))):
            raise ValueError(f"Unexpected app binding in {path}")

    notes = RELEASE_NOTES.get(version)
    if not notes or not notes.strip():
        raise ValueError(f"Add OpenAI release notes for version {version}")
    openai = manifest["extensions"]["com.openai"]
    openai.setdefault("review", {})["demo_recording_url"] = DEMO_RECORDING_URL
    files["README.md"] = render_readme(openai["interface"]).encode("utf-8")
    publication = openai.setdefault("publication", {})
    publication["release_notes"] = notes
    files["plugin.json"] = (json.dumps(manifest, indent=2, ensure_ascii=False) + "\n").encode()

    expected = {
        "X-Patsnap-Plugin-Id": manifest["name"],
        "X-Patsnap-Plugin-Version": version,
    }
    for path, transport in TRANSPORTS.items():
        config = json.loads(files[path])
        servers = config["mcpServers"]
        if set(servers) != {SERVER}:
            raise ValueError(f"Unexpected MCP server list in {path}")
        server = servers[SERVER]
        if server.pop("headers", None) != expected:
            raise ValueError(f"Review changed tracking headers in {path}")
        if server != {"type": transport, "url": "https://connect.patsnap.com/096456/logic-mcp"}:
            raise ValueError(f"Review endpoint and OAuth metadata for {path}")
        server["extensions"] = {"com.openai": {"auth": AUTH}}
        files[path] = (json.dumps(config, indent=2) + "\n").encode()
    return version


def main():
    commit = subprocess.check_output(
        ["git", "rev-parse", "refs/heads/main"], cwd=ROOT, text=True
    ).strip()
    archive = subprocess.check_output(
        ["git", "archive", "--format=zip", f"{commit}:{PLUGIN}"], cwd=ROOT
    )
    with zipfile.ZipFile(io.BytesIO(archive)) as source:
        files = {
            name: source.read(name)
            for name in source.namelist()
            if not name.endswith("/")
            and (name in {"plugin.json", ".codex-plugin/plugin.json", "LICENSE"}
                 or name in TRANSPORTS or name.startswith(("skills/", "assets/")))
        }
    version = configure(files)
    output = ROOT / "outputs/releases" / f"patsnap-lifescience-{version}-openai.zip"
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        candidate = Path(tmp) / output.name
        with zipfile.ZipFile(candidate, "w") as package:
            for name, data in sorted(files.items()):
                info = zipfile.ZipInfo(name)
                info.external_attr = 0o100644 << 16
                package.writestr(info, data, compress_type=zipfile.ZIP_DEFLATED)
        with zipfile.ZipFile(candidate) as package:
            if package.testzip() or set(package.namelist()) != set(files):
                raise ValueError("ZIP integrity check failed")
        candidate.replace(output)
    print(f"Built {output} from main at {commit[:12]}")


if __name__ == "__main__":
    main()
