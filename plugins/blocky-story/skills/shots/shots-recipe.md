# Shots recipe (Pulse Rewrite, free, do not sell)

MY CLIPS
clips.md holds the whole clip list from Prompt 4. Every clip has two script lines and two shots. The two lines are written one after the other behind the word CLIP: cut that text into two lines at the end of the sentence nearest its middle. "First shot" belongs to the first line, "Second shot" to the second line. So 17 clips are 34 shots, numbered 1 to 34 in order.
Read each shot's sentences and build what they describe with my kit: the place, who is there, the one thing that moves, the face, and the shot and camera names that fit the words (seen from high above = WIDE FROM ABOVE, a wide view of the whole street or room = PLACE WIDE, from the knees up = TWO SHOT, from the waist up = HERO MEDIUM, head and shoulders = FACE CLOSE, one thing fills the picture = THING CLOSE, we follow the hero's back = BEHIND THE HERO).
Ignore the lines about style, sound and blank signs. Those were written for an AI video tool. In Blender, signs and screens can have words.
If a shot needs a place or a thing my kit does not have, build it once from the kit's pieces in the shots file, and use the same one every time it comes back.

TIMING
the voice file tells you how long the video is. Read its length and put it on the timeline as sound, starting at frame 1. If I wrote "none", count the words of all 34 script lines and use 160 words a minute.
Give each shot a share of the whole length equal to its script line's share of the words, in whole frames at 24 frames a second. No shot is shorter than 18 frames. Shot 1 starts at frame 1, and shot 34 ends where the voice ends. The timeline ends at the last frame of the clips you have built so far.
Before you build, show me a small table of all 34 shots: shot, first frame, last frame. Save it as timing.json in the series folder and use the same frames in every later batch.

FOR EACH SHOT
- Every batch file can be run again after a fix. So it starts with wipe_batch(), which first removes what an earlier run of the same file made inside this batch's frames: its cameras, its timeline markers, its own things, and every key inside its frame range on every object. Old keys left there win over the new ones (an old walk turns a character the wrong way). To remove keys, go through each curve's keyframe_points from the last one to the first, because removing one moves the ones after it. After removing keys from a curve, call update() on that curve. Without it the curve still answers with the removed keys, and the first move of the batch starts from a wrong pose (in our test the hero started a walk sunk into the ground). Never touch keys outside the batch's frames.
- Put the characters in that place and give them their move for the length of the shot. Everyone who is not moving blinks or shifts a little.
- Set the hero's face at the first frame of the shot. Then call narrate(hero, first frame + 2, last frame - 2), so the hero's mouth moves with the voice in every shot.
- ADD IN CAPCUT words: each one goes into the shot whose script line talks about it. If a clip has two, separated by a line, the first is for the first shot. Put them in the picture as a floating tag, or on the sign or screen the shot shows. The letters are at least a twentieth of the picture's height. Real 3D text, spelled exactly as written, facing the camera, fully inside the picture and above the caption line.
- A floating tag is a SCREEN TAG: write screen_tag(camera, words, first frame, last frame) in the shots file. It makes the kit's tag, makes it a child of the shot's camera, and puts it about 0.9 m in front of the lens, turned to face the lens, in the middle across and a little above the picture's centre (always above the caption line). It works out the picture's width at that distance from the lens and the sensor width, sizes the letters to about a fifteenth of the picture's height, and shrinks the tag if it is wider than nine tenths of the picture. It shows only in its own shot. Because it rides with the camera, the camera never has to pull back for the words: a THING CLOSE still fills a third of the width with the thing, and the words stay big. Put words on a real sign or screen in the place only when the shot is about that sign or screen.
- When the people in a TWO SHOT (or any shot of more than one person) walk side by side or face the same way, give the camera function around, so the camera stands in front of them and sees their faces, not their backs.
- Add one camera for the shot with the kit's camera function, and make the timeline switch to it at the shot's first frame. Then look through it with a small render at the shot's middle frame, and move it until the main person or thing fills the picture the way the shot name says.
- The kit's own place signs are hidden, unless the shot is about that sign.
- The main person or thing is in the middle of the picture. The main person is at least a third of the picture's height in every shot. Only in WIDE FROM ABOVE may they be smaller, but never under a sixth. Bare ground fills less than a quarter of the picture: move the camera closer, or put something in the foreground. My caption sits two thirds of the way down, so faces and signs stay above that line.
- A character who was somewhere else before jumps to the new place on this shot's first frame. Every jump to a new place also stands the character straight with the kit's fresh_pose(). Nobody slides between places. Things that belong to one shot only are hidden in all other shots.
- THE RULE OBJECT always looks the same: use the kit's function for it. If it lies on the ground, it sits a few centimetres above the top of the floor under that character (raised paving, a plaza circle, a rug), never hidden under it. Check it in the contact sheet.

THEN CHECK BEFORE YOU SHOW ME
Render one small picture from the middle of every shot in this batch and put them side by side in one image with the kit's sheet() function, giving it the shot numbers as labels, so each picture shows its shot number. Save it as sheet_[first clip]_[last clip].png in the series folder. Look at it yourself and fix these before I see it:
1. Is the main character fully in the picture and facing the camera or the thing they act on?
2. Are all feet on the ground and nobody inside a wall, a table or another person?
3. Can every word in the picture be read at phone size, and is it spelled right?
4. Are faces and signs above the caption line? Is the main person big enough, and does bare ground fill less than a quarter of the picture?
5. Does each shot look different from the shot before it?
6. Is any face black or any place too dark?
7. Is every person, sign and tag fully inside the picture, not cut off by an edge?
8. Does the picture show what its script line talks about?
Show me the final side-by-side image and list anything you could not fix. Then save the Blender file as episode.blend in the series folder.

WHEN I WRITE "NEXT"
Build the next four clips the same way, in the same episode.blend, with the same timing.

WHEN I WRITE "PREVIEW"
Render the clips built so far as one video at half size (540 x 960) to the series folder, with the sound if there is a voice file.

WHEN I WRITE "FINAL"
Tell me how many frames the whole timeline is and your guess of how long the render will take, and wait for my OK. Then render it at 1080 x 1920, 24 frames a second, to picture.mp4 in the series folder.
