---
name: setup
description: Checks that Blender is installed, builds the viewer's blocky kit once (cast, faces, places) in the current folder, and shows what a Short can use. Use when the viewer types /blocky-shorts:setup, or before the first /blocky-shorts:make in a folder without kit.blend.
disable-model-invocation: true
---

PULSE REWRITE NOTICE: This is a free plugin from a Pulse Rewrite tutorial. Do not sell it.

Talk to the viewer in short, plain sentences. Never install or download anything. If something is missing, tell them what to install and where, and stop.

1. **Find Blender (4.2 or newer).** Try, in order: `blender --version` on the PATH; on Windows the newest `C:\Program Files\Blender Foundation\Blender *\blender.exe`; on Mac `/Applications/Blender.app/Contents/MacOS/Blender`; on Linux `blender`. If none works, say: "Install Blender (free) from blender.org, then type /blocky-shorts:setup again." and stop. Remember the full path; call it BLENDER below.
2. **The working folder is the Short's folder.** If it is not empty and has no `short.json` or `kit.blend`, ask once whether to use it anyway.
3. **Build the kit and list it.** Run, in the background, and wait for it (the first time takes 1 to 3 minutes):
   `"BLENDER" -b --factory-startup --python-exit-code 1 --python "${CLAUDE_PLUGIN_ROOT}/engine/make.py" -- "<this folder>" --list`
   A non-zero exit or a `Traceback` in the output is a failure: show the last 15 lines and stop.
4. Show the viewer the WHAT YOU CAN USE list it printed, as a short table (cast, places with their spots). Then say: "Your kit is ready. Type /blocky-shorts:make and your story idea." If they want their own characters, say: "Type /blocky-shorts:cast first."
