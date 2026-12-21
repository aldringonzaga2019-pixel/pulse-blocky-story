# Kit recipe (Pulse Rewrite, free, do not sell)

MY RULE, MY HERO, MY SERIES MARK, MY CAST and MY PLACES come from series.md.

THE LOOK
Bright, blocky and full of small parts, like a 3D block game. People are box figures: a box head, a box body, two box arms, two box legs, with only slightly rounded edges. Faces are DRAWN on the front of the head with flat shapes. Clothes have detail: a pocket, strings, cuffs, a belt, a collar. Places are full: houses with board lines and window frames, puffy clouds made of balls, small things on the ground, people in the background. No logos and no text on clothes.
This is MY OWN blocky style. Do not copy the avatar, the faces, the logo or the items of Roblox, Minecraft, LEGO or any other game or toy. To keep it mine, every character has: a head that is a rounded box (not a cylinder), my own drawn face (oval eyes with a white dot, round pink cheeks), hair made of chunky clumps, and MY SERIES MARK.

STEP 1 - THE FILE
Blender has a new file open. Delete the cube, the light and the camera that are in it. Metric units. 24 frames a second. Picture size 1080 x 1920 (upright). The fast real-time renderer, not the slow one. The Standard colour look, so colours stay bright (set it and read it back; if it did not change, tell me). Soft shadows on. A sky that is light at the horizon and deep blue at the top, with a function to switch it to dusk or night. One warm sun from the camera side and one soft fill light with no shadow, so no face is ever black.
At the very top of kit.py, start the FUNCTION LIST now: every function, one line on what it does and what it takes, under the name of its step. After EVERY later step, add that step's functions to the list before you go on. A list that stops after STEP 1 is the most common mistake.

STEP 2 - ONE CHARACTER MAKER
One function that builds a box figure about 1.3 metres tall from separate boxes: head, body, two arms as thick as the legs, two legs, shoes, and hair made of a cap of boxes plus 8 to 12 small clumps turned a little each way. Each arm, each leg and the head turns around its own joint (shoulder, hip, neck), so they can swing. For that, each part's origin sits at its joint. The whole figure hangs under one empty object at its feet, so I can move, turn and resize it with one object.
A thing a person carries is held in the hand at hip height and never touches the ground.
Inputs: name, skin colour, hair colour, hair shape (short / spiky / long / bun), top colour, bottom colour, top style (tee / hoodie / shirt / suit / apron), bottom style (trousers / shorts / skirt), size, and one thing they carry or wear (or nothing).
Build the clothes detail from thin flat boxes just in front of the body. Bare arms, hands and legs are the skin colour. MY SERIES MARK goes on the chest of every character.
The face is drawn with flat shapes just in front of the head: two oval eyes with a white dot, two eyebrow lines, two round cheeks, and five mouths (a smile, a frown, an open mouth, a wavy line, a straight line) of which only one shows.
A second function sets the face to calm, happy, sad, shocked, angry or thinking at a given frame. For shocked, a big white circle appears behind each eye and the eye gets small. Parts that are not showing are shrunk to almost nothing, not deleted. The face must JUMP at that frame, not slide: after you add each key, set that key's interpolation to constant, and check it by reading it back. In new Blender versions an action has no fcurves list of its own; its curves are inside its layers, strips and channel bags. Look there. The eyebrows stay visible under the hair in every face.

STEP 3 - MOVES
One function per move, each taking a character, a start frame and an end frame:
walk to a point, run to a point, turn head, raise both arms, point, sit down, stand up, fall over, jump, pick up, carry, push, hum (the body sways a little).
Walking and running swing the arms and legs and lift the body a little. A walk or run moves at ONE steady speed (linear, never faster in the middle). These numbers come from measuring the real channel, so keep them:
- A walk is brisk: 4 steps a second (one step every 6 frames at 24 frames a second), legs swing about 35 degrees each way, arms about 34.
- A run is 6 steps a second (one step every 4 frames), legs about 50 degrees, arms about 60, a bigger bounce and a small lean forward.
- Count the steps from the distance (distance divided by the biggest stride), not from the time. If the walk is done before the shot ends, the character arrives early and stands alive for the rest. Never slow the steps down to fill the time. Size each leg swing to the step, so the foot on the ground stays where it is and never slides. Feet stay on the ground.
Other movements start and stop softly.
IMPORTANT, keys: Blender gives a new key the interpolation of the key before it. So after any jump or fresh_pose (constant keys), every key of a walk or run would also become constant, and the legs would snap from one pose to the next with nothing in between. Your key helper must set the interpolation of EVERY key it adds: bezier for soft moves, linear for the walking position, constant only for jumps, hiding and face swaps. Read it back.
Also a wave, a talking mouth and a singing mouth for the face function. Talking changes the mouth every 5 frames (about 5 times a second).
And narrate(character, first frame, last frame): the story is told in the hero's voice, so while it plays the hero's mouth changes every 4 to 7 frames (about 4 times a second): the face's own mouth, a small open mouth, the own mouth again, a big open mouth. A shocked face keeps its open mouth and only changes its size. The face's own mouth comes back at the last frame.
One more function keeps a character alive for a range of frames: it blinks, breathes, shifts its weight from side to side, lets the arms sway a little and turns its head now and then. Nobody is ever frozen.
Two helpers every video needs: put(character, place, spot, frame) makes a character jump to a spot on that frame, and show(thing, first frame, last frame) makes a thing visible only between those frames.
put() also stands the character straight on that frame, as a jump: arms down, legs straight, hips at their normal height, no tilt. Make it its own function, fresh_pose(character, frame). A sitting pose, a raised arm or half a step from an earlier shot must never carry into the next shot.
Two more for checking: snap(path, camera, frame, size) renders one small still picture, and sheet(paths, out_path, labels) puts small pictures side by side in one image. sheet() writes each label (the shot number) in big dark figures on a white box in the top left corner of its picture, so every picture in the sheet can be told apart at phone size.

STEP 4 - PLACE PIECES
One function for each: ground with soft patches, small stones or grass spread on the ground, road, board house with a roof, tall block with rows of windows, puffy cloud, palm or tree, crate, barrel, market stand, street lamp, fence, pier, boat, table, chair, bed, shelf with books, a room (three tall walls and a floor, open to the camera, no ceiling), a door, a sign with words on it, a screen with words on it, a floating tag with words on it, a crowd of 4 to 8 full characters in random colours, and a far crowd of simple still people that share one mesh.
When a piece has many small parts (window grids, boards, stones), join them into ONE object, so the file stays fast.
Words on signs, screens and tags are real 3D text, thick and easy to read from far away. Every word is spelled exactly as I give it. In the kit, signs carry only the short name of their place (for example FISH MARKET). The story words come later.
THE RULE OBJECT: if MY RULE has an object, write rule_object() that makes one of them, and rule_pile() that makes a pile or a box of them. Use exactly these two names.
If THE RULE OBJECT lies flat on the ground (a shadow, a mark, a puddle), do not give it one fixed height like 1 cm. Raised paving, a plaza circle or a rug would hide it. Keep it a few centimetres above the top of whatever floor is under that character in that place, and check it in a test picture on every kind of floor.

STEP 5 - CAMERA
One function that adds the camera for one shot. It takes a SHOT name and a CAMERA name from the two menus below, the spot the shot is about, a start frame and an end frame, and two optional inputs: who (the people who must be in the picture) and around (how many degrees the camera walks around the subject: 0 = straight in front of it, plus = towards one side). The camera moves slowly and smoothly, and the timeline switches to it at the start frame (a marker bound to that camera).
SHOT names: WIDE FROM ABOVE / PLACE WIDE / TWO SHOT / HERO MEDIUM / FACE CLOSE / THING CLOSE / BEHIND THE HERO
CAMERA names: SLOW PUSH IN / SLOW PULL BACK / RISE UP / SINK DOWN / FOLLOW / SMALL SIDE DRIFT / STILL
My picture is upright and narrow. Place every camera by what must be IN the picture, not by a fixed distance: after you add a camera, look through it and move it until the framing below is true. Set every camera's sensor fit to horizontal, so the lens numbers mean the narrow side of my picture. Use wide lenses close to the subject, like a phone held near: about 20 mm for the wide shots and BEHIND THE HERO, 24 mm for HERO MEDIUM and TWO SHOT, 35 mm for FACE CLOSE and THING CLOSE. The subject sits in the middle of the picture. PLACE WIDE is low, near the ground, looking a little up. HERO MEDIUM shows the hero from the head to the knees. In FACE CLOSE the head fills most of the width. For THING CLOSE, the thing fills about a third of the picture's width. In a TWO SHOT the people stand less than 1.2 metres apart. Without around, a TWO SHOT picks its side from the line between the two people; when they walk side by side or face the same way, that line can put the camera behind them, so around must win over that choice.
WIDE FROM ABOVE looks down at about 50 degrees: the place fills the picture, no sky shows, and people are still easy to see. In PLACE WIDE the people are at least a third of the picture's height, and something stands in the foreground so bare ground is less than a quarter of the picture.
My one-word captions go on top of the picture, two thirds of the way down. So keep faces and signs above that line.
Before the camera function reads where a person or a thing is, it goes to the shot's middle frame (scene.frame_set(middle frame)) and updates the view layer (bpy.context.view_layer.update()). A thing shown with show() only in its own shot is hidden at every other frame, and Blender does not place hidden things: their corners read as the centre of the world, and the camera aims at nothing.
One trap: when a camera is tied to a timeline marker, a render at that frame uses that camera, whatever camera you picked. Always check which camera a test picture really used, and look through the camera with a render, not with the viewport.

STEP 6 - BUILD MY SERIES
Build MY HERO and every person in MY CAST with the character maker, standing together in one spot of their own, away from the places. No named person stands in a place yet. The shots put them there later. Where my lists do not say a hair shape, a clothes style or a size, pick what fits the person. Build every place in MY PLACES as its own collection, 40 metres apart from each other, so I can switch places by moving the camera. Fill every place: at least 20 separate things in an outdoor place and 12 in a room, tall things behind the people, clouds in the sky, and a far crowd where people would be.
Write one function, build_series(), that builds all of it again from nothing. Write a second one, load_series(), that finds my characters and places again in a file that is already built, so a new chat can use them without rebuilding.
The FUNCTION LIST at the top of kit.py now has every function of STEPS 1 to 6, each with one line on what it does and what it takes. A new chat reads that list first. I must be able to open a new empty file, run kit.py, call build_series(), and get the same series.

STEP 7 - SHOW ME
Render these still pictures at 540 x 960 into the series folder. Look at each one yourself first and fix what is wrong (a face part hidden by hair, feet under the ground, a person inside a wall, empty ground filling half the picture, a black face). Then show them to me:
1. my hero from the front, head to knees, calm face, with a little space left and right of the arms
2. my hero's face, shocked
3. the first place from above, the whole place inside the picture
4. my hero and one other person in a TWO SHOT in the first place, from the knees up, filling most of the width
5. the six faces of my hero in two rows of three, each close enough to read
Then tell me in five lines or fewer what you built and anything that still looks wrong.

STEP 8 - SAVE
First check the FUNCTION LIST at the top of kit.py: compare it with every def in the file (skip the ones whose name starts with _). Every function of STEPS 1 to 6 must be on it, under its step. Add what is missing. Then clean up: remove the test cameras, the timeline markers and every key you made for the test pictures, and set every face back to calm. The saved kit has no animation in it. Then save the Blender file as my-series-kit.blend in the series folder, next to kit.py.
