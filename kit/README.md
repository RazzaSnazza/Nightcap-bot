# Nightcap Bot video kit

Gentle bedtime stories for children aged about 4 to 8. British English, simple words, short sentences, a calm ending. Nothing frightening, no danger to copy, no trusting strangers, no real people, brands or existing characters.

## The regular cast
- **Nightcap Bot**: the storyteller, a robot in a starry nightcap. Kind, a bit silly.
- **Pip**: a very small mouse with a very big red scarf. Brave and helpful. (he)
- **Olive**: a wise owl who looks after everyone. (she)
- **Ember**: the smallest dragon on the snowy hill. Puffs warm air, never flames. (she)
- **Mara**: the lighthouse keeper in a yellow raincoat. (she)
- **Wisp**: a fluffy little cloud. (she)
Also drawn: star, moon, boat, flower, hedgehog, lighthouse. Use one to three regulars in most stories. New friends are welcome: write a function in cast.py and add it to draw().

## Setup, both kinds
Copy kit/short or kit/long into an empty work folder outside the repository, copy setup.sh in, run `bash setup.sh`. It fetches the narrator voice and the font.

## Short video: 1080x1920, 62 to 80 seconds (never under 61)
1. say.py: replace the list L (words, pause in seconds). 120 to 160 words. Run it: writes voice.wav and cues.json and prints the times.
2. short.py: set TITLE and SHOTS from those times, write back() and scene() for the story, one shot every 4 to 8 seconds, with characters that move and react to the words. Keep the robot ending.
3. sheet.py: set T to one time per shot, run, LOOK at sheet.jpg, fix, look again.
4. audio.py: change the bell times to match what happens on screen.
5. `python3 audio.py && python3 render.py`, then
   `ffmpeg -y -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-15:TP=-1.5 -ar 48000 -c:a aac -b:a 192k -movflags +faststart -shortest NAME.mp4`
Captions sit near y=1390. Keep faces above y=1250.

## Long video: 1920x1080, 10 to 14.5 minutes (never 15 or more: unverified YouTube accounts are refused)
1. stories.py: Nightcap Bot's cosy welcome, six or seven new stories, and a slow goodnight. About 17 lines a story, 120 to 200 words each. The format is explained at the top of the file.
2. `python3 say_long.py` takes about 12 minutes: run it in the background. Writes voice.wav and long.json. If the total is under 600 or over 860 seconds, add or cut lines and run it again.
3. New places go in place() in cast.py. Characters stand at y 890 to 915, above the captions.
4. `python3 sheet_long.py`, LOOK at sheet.jpg, fix, look again. You can pass times in seconds.
5. `python3 audio_long.py && python3 render_long.py` takes about 7 minutes: run it in the background. To redo one part, delete that p###.mp4 (20 seconds each) and run render_long.py again.
6. Join as above with NAME.mp4, but use loudnorm=I=-18:TP=-2 and -b:a 128k.
7. thumb.py: change the words, characters and place, run, look. 1280x720 PNG, under 2 MB.

## Look
Dark outlines #17103F, night #2A1F6B, moon #FFC83D, red #F0483E, violet #7A55F2, pale #FFF3CC, teal #46C2AE. No fast flashing.
