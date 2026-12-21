---
name: cast
description: Changes the blocky cast for this folder (names, skin, hair, clothes, one item) by writing cast.json, then rebuilds the kit. Use when the viewer types /blocky-shorts:cast or asks for their own characters.
disable-model-invocation: true
argument-hint: "[describe your characters]"
---

PULSE REWRITE NOTICE: This is a free plugin from a Pulse Rewrite tutorial. Do not sell it.

The viewer describes their characters in `$ARGUMENTS` (or ask once: "Who is in your story? Name each one and say what they look like."). The first one is the hero, who tells every story.

Write `cast.json` in the working folder: a list of 2 to 6 people, the hero first:

```json
[
 {"name": "Hero", "look": {"skin": "skin_warm", "hair": "black", "hair_shape": "short", "top": "teal", "bottom": "sand", "top_style": "hoodie", "bottom_style": "shorts", "hero": true}},
 {"name": "Kael", "look": {"skin": "skin_light", "hair": "brown", "hair_shape": "short", "top": "yellow", "bottom": "jeans", "top_style": "shirt", "bottom_style": "trousers", "item": "umbrella"}}
]
```

Allowed values (anything else breaks the build):
- skin: skin_light, skin_warm, skin_tan, skin_dark, or a colour like "#e9b891"
- hair: black, brown, blonde, grey, white, red, orange, or a colour like "#7a4a2b"; hair_shape: short, spiky, long, bun
- top / bottom: white, black, grey, red, orange, yellow, green, teal, blue, darkblue, purple, pink, brown, sand, khaki, cream, jeans, or a colour like "#1fa7a0"
- top_style: tee, hoodie, shirt, suit, apron, armor; bottom_style: trousers, shorts, skirt
- chest_print: up to 5 letters printed big on a hoodie (default "STAR", with two small stars); "" turns it off
- item (one, optional): umbrella, cane, roller, flashlight, spraycan, bag, book, sunglasses, hat
- size: 0.9 to 1.1 (1.0 = normal); the hero has "hero": true

No famous characters, game avatars or real people: make them the viewer's own.

Then delete `kit.blend` in the working folder (only that file) and run /blocky-shorts:setup's step 3 command to rebuild it. Show the cast list it prints.
