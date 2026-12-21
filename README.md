# Blocky Story for Claude Code

A free plugin from a Pulse Rewrite tutorial. It helps you make "In this town" blocky 3D story videos in Blender with Claude Code. **Free. Do not sell it.**

## What you need
- Blender (free)
- Claude Code (needs a paid Claude plan)
- Your answers from the Echomap Prompts 1, 3 and 4 (the story, the hero, the clip list), and your voiceover file

## Install (once)
Open Claude Code and type:

```
/plugin marketplace add OWNER/REPO
/plugin install blocky-story@pulse-rewrite
```

Or from a terminal:

```
claude plugin marketplace add OWNER/REPO
claude plugin install blocky-story@pulse-rewrite
```

## Use it
1. Make a new empty folder for your series, open a terminal in it, and type `claude`.
2. `/blocky-story:start`: makes `series.md` and `clips.md`. Paste your answers into them.
3. Open Blender, then `/blocky-story:connect`: checks the Blender connection or shows you how to connect it.
4. `/blocky-story:kit`: builds your hero, cast, places and cameras once (about 15 to 20 minutes).
5. `/blocky-story:shots`: builds your video four clips at a time. Then `next`, `preview` and `final`.

If Blender closes, open it again and add `continue` to the same command, for example `/blocky-story:kit continue`.

The kit is big work for Claude. On a smaller plan you may hit your usage limit in the middle. That's fine: everything is saved in `kit.py`. Wait until your limit resets, keep the same Blender file open, and type `/blocky-story:kit continue`.

## The Blender bridge
The connection uses **MCP for Blender**, a free community tool. It is not made by Blender or by Anthropic. Read its page before you install it. `/blocky-story:connect` shows the steps for Windows, Mac and Linux.

## What it never does
- It never installs anything for you, and never downloads or generates paid models.
- It never renders the full video until you type `final` and say OK.
- It does not copy Roblox, Minecraft, LEGO or any other game's look. The characters are your own design.
