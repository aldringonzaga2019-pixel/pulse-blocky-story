# Blocky Shorts for Claude Code

A free plugin from a Pulse Rewrite tutorial. Type one idea, get a blocky 3D YouTube Short made in Blender. **Free. Do not sell it.**

The steps follow the workflow Mr omi (@mr_omix) shows on YouTube: ready-made characters, sticker faces, fixed places, a motion pass, then one prompt to a whole Short. This plugin is our own free version of those steps, with our own characters, faces and places. It is not made by or tied to Mr omi, Roblox, Blender or Anthropic.

## What you need
- Blender 4.2 or newer (free, blender.org)
- Claude Code (needs a paid Claude plan)
- Optional: one voice file per line of your story (any voice tool)

No Blender add-on and no bridge: the plugin runs Blender in the background by itself.

## Install (once)
In Claude Code:

```
/plugin marketplace add OWNER/REPO
/plugin install blocky-shorts@pulse-rewrite
```

## Use it
1. Make an empty folder, open a terminal in it, type `claude`.
2. `/blocky-shorts:setup` finds Blender and builds your kit once (1 to 3 minutes).
3. Optional: `/blocky-shorts:cast` with your own characters.
4. `/blocky-shorts:make In this town, nobody is allowed to sneeze` writes the story, checks every picture, and makes a preview.
5. Put your voice files in `voice/` (01.wav, 02.wav ...), then `/blocky-shorts:make final`. You get `short.mp4`, 1080 x 1920.

## What's inside
- `engine/kit.py`: the cast maker, six sticker faces, moves (walk, run, jump, point, sit, ...), seven places (town square, brick street, glass tower, fish market, home, alley, cellar), cameras.
- `engine/make.py`: reads `short.json`, times every line from its voice file, builds the shots, adds captions and sounds, renders.
- `engine/sfx.py`: ten sound effects made with code. Nothing is downloaded.

## What it never does
It never installs or downloads anything, never uses paid models, and only writes inside your Short's folder.
