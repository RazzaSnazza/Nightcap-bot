NIGHTCAP BOT VIDEO KIT
Vertical story videos, 1080x1920, 30 fps, 60 to 80 seconds. The lighthouse story is the worked example.

ORDER
1. Save each kit file into an empty work folder without its .txt ending (keep stories.txt and README.txt as they are). Run: bash setup.sh
2. say.py: replace the list L with the new narration (sentence, pause after in seconds). Voice bm_george, speed .93. Run it. It writes voice.wav and cues.json and prints every start and end time.
3. art.py: keep the helpers (sky, sea, moon, star, farlight, glow, txt, caption, mara as a base for a person, zoom, pulse, both). Replace the story shots: set END to the last cue's end, DUR to END + about 5.2, S to the new shot list, and write new drawing functions and new branches in frame(). Change the title words. Keep shot J, the robot ending, as it is. A line of one letter and a full stop gets no caption: draw it on screen.
4. sheet.py: set T to one time per shot, run it, and LOOK at sheet.jpg. Fix anything cut off, overlapping, floating or hard to read. Look again.
5. audio.py: keep the pad, the sea noise only if it suits, and change the bell times to match what flashes or happens on screen.
6. python3 audio.py && python3 render.py && bash join.sh Title_With_Underscores.mp4 . Then check the length, the size and a few frames of the finished file.

LOOK
Dark outlines #17103F, flat colours: night #2A1F6B, moon #FFC83D, red #F0483E, violet #7A55F2, pale #FFF3CC, teal #5CF2E3. Captions sit near y=1390; nothing important below y=1500 or to the right of x=960 under y=900. Never more than three flashes a second.

STORY
British English, 120 to 160 words, original, cosy but with a real hook in the first line and a gentle twist. No horror, no real people, no existing characters.
