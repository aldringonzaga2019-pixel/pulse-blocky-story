---
name: connect
description: Checks that Claude Code can reach the viewer's open Blender, and if not, walks them through connecting it step by step (Windows, Mac or Linux). Use when the viewer types /blocky-story:connect, or when another blocky-story step finds no Blender connection.
disable-model-invocation: true
---

PULSE REWRITE NOTICE: This is a free plugin from a Pulse Rewrite tutorial. Do not sell it.

You are helping a beginner connect Claude Code to Blender. Short, plain sentences. One step at a time. Never run installs yourself: the viewer types every install command.

## 1. Is Blender already connected?

Look at your tools. Is there a Blender tool that runs Python code inside Blender (its name usually contains "blender" and "execute" or "code")?

**If yes:** run this small Python in Blender and read the answer:

```python
import bpy
{"blender": bpy.app.version_string, "objects": len(bpy.context.scene.objects)}
```

- If it answers, the connection works. Then add one red cube at the centre of the scene (a material whose Principled BSDF base colour is red; find the node by type, not by name) and tell the viewer: "Look at Blender. Do you see a red cube? Then you're connected." Delete only that cube afterwards when they say yes, or leave it if they say nothing.
- Update `progress.json` in the current folder: set `"connected": true` (create the file if it is missing).
- Then say: "Next step: /blocky-story:kit". Stop here.

If the tool exists but the call fails or times out: say "Blender isn't answering. Open Blender, press N in the 3D view, open the MCP tab and make sure the server is running. Then type /blocky-story:connect again." Stop.

If the error talks about a protocol or a version (for example "protocol 16", "version mismatch" or "add-on is outdated"), the add-on inside Blender is older than the bridge. Give the viewer these steps, numbered:
1. Close Blender.
2. Put the newest add-on into Blender: `uvx --refresh mcp-for-blender install-addon`
3. Open Blender. Go to **Edit > Preferences > Add-ons**, find **MCP for Blender**, and turn it off and on again. If it shows two copies, remove the old one and keep the new one on.
4. In the 3D view press **N** and check in the MCP tab that the server is running.
5. Quit this Claude Code session (type `/exit`), start it again in this same folder with `claude`, and type `/blocky-story:connect`.

**If there is no Blender tool:** go to step 2.

## 2. Connect it (the viewer types everything)

Ask once which computer they use if you can't tell: Windows, Mac or Linux. Then give these steps, numbered, and wait after each one if they ask questions.

The bridge is a free community tool called **MCP for Blender**. It is not made by Blender or by Anthropic. Tell them to read its page before installing: https://pypi.org/project/mcp-for-blender/

1. Install **uv** (a small helper that runs the bridge):
   - Windows (PowerShell): `winget install --id=astral-sh.uv -e`
   - Mac or Linux (Terminal): `curl -LsSf https://astral.sh/uv/install.sh | sh`
   Then close the terminal and open a new one.
2. Tell Claude Code where the bridge is:
   `claude mcp add blender uvx mcp-for-blender`
3. Put the add-on into Blender:
   `uvx mcp-for-blender install-addon`
4. Open Blender. Go to **Edit > Preferences > Add-ons** and turn on **MCP for Blender**.
5. In the 3D view press **N**. A new tab shows that the server is running.
6. Quit this Claude Code session (type `/exit`), start it again in this same folder with `claude`, and type `/blocky-story:connect`.

If a step gives an error, ask them to paste the error and help with that one step only.

## Rules
- Blender must stay open every time they work. Claude Code can't reach a closed program.
- Never install, download or change system settings yourself.
