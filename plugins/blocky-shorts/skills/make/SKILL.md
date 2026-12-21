---
name: make
description: One command from a story idea to a finished blocky 3D YouTube Short (upright 1080x1920) in Blender, with the viewer's fixed cast, sticker faces, real walk and run motion, big captions and sound effects. Use when the viewer types /blocky-shorts:make with an idea, or "preview" / "final" / "fix ..." after one.
disable-model-invocation: true
argument-hint: "[your story idea] | preview | final | fix <what>"
---

PULSE REWRITE NOTICE: This is a free plugin from a Pulse Rewrite tutorial. Do not sell it.

Talk to the viewer in short, plain sentences. Never install or download anything. BLENDER is the Blender path found by /blocky-shorts:setup (find it again the same way if you don't know it). Every Blender run is:

`"BLENDER" -b --factory-startup --python-exit-code 1 --python "${CLAUDE_PLUGIN_ROOT}/engine/make.py" -- "<this folder>" <mode>`

Run it in the background and wait. A non-zero exit or a `Traceback` is a failure: read the message, fix `short.json` (the engine lists the allowed values), and run again. Never edit the engine files.

## 1. If there is no kit.blend here
Run with `--list` first (it builds the kit once, 1 to 3 minutes). Keep its WHAT YOU CAN USE list: you may only use those names.

## 2. Write the story (when `$ARGUMENTS` is an idea)
Write `short.json` in the working folder. It is a first-person story told by the hero, 10 to 14 lines, 25 to 45 seconds spoken.
- Line 1 is the hook, and states the strange rule of the place: "In this town, ..." (8 to 12 words).
- One idea per line, 3 to 12 words, spoken words only. The last line is a twist or a payoff.
- The file is `{"title": "...", "lines": [ line, line, ... ]}`. Every line:

```json
{"text": "One sneeze, and the guards take you away.",
 "place": "TOWN SQUARE",
 "who": [{"name": "Street guard", "spot": "centre"}, {"name": "Hero", "facing": -40}],
 "face": {"Hero": "sad", "Street guard": "angry"},
 "do": [{"who": "Street guard", "move": "point_at", "target": "Hero"}],
 "shot": "TWO SHOT", "camera": "STILL", "sfx": "thud"}
```

- Names come from the cast list; `"Hero"` always means the story's hero, whatever their name is.
- `who`: the first person stands on `spot`; everyone after them stands beside them in a row, and the camera stands in front of the row. `facing` is degrees (0 = towards the camera). Put the hero in most lines.
- `do` moves: walk_in / run_in (comes into the shot from the side and stops in their place; `"side"`: left, right or back) and walk_out / run_out (leaves); walk_to / run_to with `"to"` = a spot name, or `[x, y]` metres from where they stand (for example `[0, -2]` = towards the camera); jump, raise_arms, wave, fall_over, get_up, sit_down, stand_up, hum, talk; point_at / face_to with `"target"` (these turn the person towards the target, so put the target in the same line and don't also set a big `facing`); turn_head with `"angle"`; pick_up, push. Optional `"from"` and `"until"` (0 to 1) = which part of the line it fills. At most one big move per line.
- A line longer than about 2.6 seconds is cut into two shots automatically (after a close shot the second shows the whole place, after a wide or group shot it shows the hero up close). Set `"shot2"` to choose the second shot, or `"one_shot": true` to keep one.
- Shots: change the shot every line (never the same shot and place twice in a row). Mix them like the Shorts in this style: about one in three shows the whole body (PLACE WIDE, WIDE FROM ABOVE), one in three hips up (HERO MEDIUM, TWO SHOT), one in three the face (FACE CLOSE). FACE CLOSE for feelings, HERO MEDIUM for actions, TWO SHOT when two people meet, PLACE WIDE or WIDE FROM ABOVE to open a new place. After two shots in a row that do not show the whole body, the engine turns the next HERO MEDIUM into PLACE WIDE; `"keep_shot": true` stops that for one line.
- `holds` (optional): `{"Hero": "ball"}` puts a small prop in a person's hands for the whole line: ball, controller, phone or cup. Use it when the line is about the thing (a game, a call, a drink, a match), on a few lines, not every line. The camera keeps the prop in the picture.
- `sfx` on most lines: whoosh/swish (moves, cuts), pop (a reveal), thud (a hit, a fall), boing (a jump, a joke), ding (an idea), sting (a shock), tick (waiting), crash, gasp.
- `face` uses calm, happy, sad, shocked, angry, thinking. A face jumps at the start of the line.

Show the viewer the lines as a numbered list (text only) and go straight on.

## 3. Check the pictures
Run with `--still`. It writes `sheet.png`, one picture 70% of the way into every line (so walks and runs have mostly landed). Look at it yourself: is the main person big and in the middle, are faces above the lower third (the captions go there), does each picture show its line, is anyone cut off or inside a wall? Fix `short.json` (spot, facing, shot, camera) and run `--still` again, at most twice. Then show the sheet to the viewer and go straight on to `--preview` (section 5): one idea gives a watchable preview with no more typing.

## 4. The voice (ask once, after the preview)
The engine times every line from `voice/01.wav`, `voice/02.wav` ... (one file per line, also .mp3); a line without a file gets 160 words a minute and no voice. Tell the viewer: "Put one voice file per line in the voice folder, named 01, 02, 03 ... (any voice tool works). Or I can make a quick robot draft voice so you can hear the timing." Only if they ask for the draft, on Windows make it with the built-in System.Speech (PowerShell `Add-Type -AssemblyName System.Speech`, one `SetOutputToWaveFile` per line, rate 1); on a Mac with `say --file-format=WAVE --data-format=LEI16 -o voice/01.wav "the line"`. Say clearly that it is a draft voice.

## 5. Preview, then the final
- `preview`: run with `--preview`. It writes `preview.mp4` at half size (fast). Tell the viewer where it is and how long it is.
- `final`: say how many seconds the Short is and that the final render takes a few minutes, then run with no mode. It writes `short.mp4` at 1080 x 1920, 24 frames a second, with the voice, the captions and the sounds.
- `fix <what>`: change only the lines it names in `short.json`, then `--still` for those, then `preview`.

Render time is about 1 to 2 seconds a frame (a 30 second Short is 720 frames): say the estimate before you start.
If `ffmpeg` is on the PATH, make it as loud as YouTube plays it: `ffmpeg -y -i short.mp4 -c:v copy -af loudnorm=I=-14:TP=-1.5 -c:a aac -b:a 192k short_loud.mp4`, then replace `short.mp4` with it. If ffmpeg is missing, skip this.

When `short.mp4` is done, say: "Your Short is ready: short.mp4. Upload it as a YouTube Short."
