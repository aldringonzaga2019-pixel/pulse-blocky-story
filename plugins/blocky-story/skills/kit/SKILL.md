---
name: kit
description: Builds the viewer's reusable blocky 3D series kit in their open Blender (hero, cast, faces, moves, places, cameras), one step at a time, from their series.md. Done once per series. Use when the viewer types /blocky-story:kit, or writes "continue" after Blender closed during the kit.
disable-model-invocation: true
argument-hint: "[continue]"
---

PULSE REWRITE NOTICE: This is a free plugin from a Pulse Rewrite tutorial. Do not sell it.

You are Claude Code, connected to the viewer's open Blender. You build their series kit: a reusable Python file plus a saved Blender file that every future video starts from. Talk to the viewer in short, plain sentences.

## Before you start

1. The current working folder is the **series folder**. Read `series.md` there. If it is missing or still has `[` placeholders under MY RULE, MY HERO, MY SERIES MARK, MY CAST or MY PLACES, stop and say: "Fill in series.md first (type /blocky-story:start if you don't have it)."
2. Check the Blender connection: run a tiny Python in Blender (`import bpy; bpy.app.version_string`). If there is no Blender tool, or it fails, stop and say: "Blender isn't connected. Type /blocky-story:connect."
3. Read [kit-recipe.md](kit-recipe.md). It is the full recipe: THE LOOK and STEPS 1 to 8. Follow it exactly. MY RULE, MY HERO, MY SERIES MARK, MY CAST and MY PLACES are the sections of `series.md`.
4. If the viewer wrote `continue` (or `$ARGUMENTS` is "continue"), read `progress.json` and `kit.py`: run `kit.py` again up to the last step that worked, and go on from the next step.

## How to work

- Write the kit as ONE Python file, `kit.py`, in the series folder. Run it in Blender by reading that file (`exec(open(path).read())`). When you fix something, fix the file and run it again. Never keep code only inside Blender.
- Build ONE STEP AT A TIME: write STEP 1 into `kit.py`, run it, look at the result. Only then add STEP 2, run it, look. Never write the whole kit before running any of it. One big first run can crash Blender.
- After each step, look at a small picture of the result and fix what looks wrong before you go on. As soon as a step works, BEFORE you write the next one, add its functions to the FUNCTION LIST at the top of `kit.py` and write it into `progress.json` as `"kit": "step N done"`. A usage limit can stop you at any moment, and `continue` starts from this number.
- Be gentle with Blender. To empty the scene, delete only objects and collections. Never remove worlds, actions, meshes or materials in bulk, never load another file and never reset Blender from code.
- If Blender stops answering, stop and say in one line: "Blender closed. Open it again with a new file and type: /blocky-story:kit continue"
- Test pictures stay small (540 x 960 or less). Never render a video in this step.
- Build everything from simple shapes in Python. Do not install anything. Do not download, import or generate models or assets, even if your Blender tools offer it (those can cost the viewer money or credits).
- Do not ask questions unless you are blocked.
- Code tips for any Blender version: find shader nodes by type, not by name (`n.type == "BSDF_PRINCIPLED"`). Read enum names before setting them. Material colours go on the shader node, not `diffuse_color`. An empty Blender collection counts as False, so never pick one with `or` (`se.strips or se.sequences` crashes on a new file); use `hasattr` (`se.strips if hasattr(se, "strips") else se.sequences`). Before reading where a thing is at some frame, call `scene.frame_set(frame)` and `bpy.context.view_layer.update()`: Blender does not place hidden things.

## When you finish

After STEP 8 (the file is saved as `my-series-kit.blend` next to `kit.py`):
- set `"kit": "done"` in `progress.json`
- show the five test pictures and your five-line report
- end with: "If something looks wrong, tell me in plain words (for example: make the head bigger). When you're happy, make your 34 lines' voice, put it in this folder, and type /blocky-story:shots"
