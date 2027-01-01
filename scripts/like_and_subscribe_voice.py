"""The voices for "Never Skip DEREK": every line read by its own free Kokoro voice, joined into audio/vo_raw.wav."""
import os, sys
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K = os.path.expanduser("~/.cache/kokoro/")
tts = Kokoro(K + "kokoro-v1.0.onnx", K + "voices-v1.0.bin"); SR = 24000
V = dict(n=("am_puck", 1.1, 1.0), d=("am_fenrir", 1.12, 1.5), flat=("am_puck", .92, .8), nana=("bf_isabella", .9, 1.0), cam=("am_onyx", .95, .95), yell=("am_puck", 1.12, 1.5), slow=("am_puck", .95, 1.0))
L = [  # who, words, pause after
 ("n", "In this town, if you don't like and subscribe, the YouTuber moves in.", .14), ("slow", "Forever.", .34),
 ("n", "The mayor skipped one fishing video. Now a man fishes in his bathtub.", .36),
 ("n", "And one more rule.", .14), ("n", "It counts for everybody.", .14), ("slow", "Even YouTubers.", .4),
 ("n", "I'm Finn.", .14), ("n", "I was watching Derek. He has nine million subscribers.", .16), ("n", "And one volume.", .2),
 ("d", "Smash that like button!", .26), ("n", "I was eating cereal. So I skipped it.", .2), ("slow", "One time.", .42),
 ("slow", "Knock.", .3), ("slow", "Knock.", .42), ("d", "What is up, guys! Welcome back to Finn's kitchen!", .26),
 ("n", "His cameraman was already in our fridge.", .26), ("d", "Today, we're waking up his mom! At three A M!", .22),
 ("flat", "Derek, no.", .36), ("n", "It went wrong.", .2), ("n", "She had a slipper.", .38),
 ("n", "Day two. A giant red arrow started following me. I was just brushing my teeth.", .34),
 ("n", "Day five. Grandma got a sponsor.", .2), ("nana", "This nap is brought to you by soup.", .36),
 ("n", "Day nine was my birthday. I leaned in to blow out the candles.", .12), ("d", "Part two tomorrow!", .34),
 ("yell", "Okay! I'll subscribe! Look!", .24), ("d", "Too late, bro. You're content now.", .4),
 ("n", "That night, the red arrow slept next to me.", .24), ("n", "And that's when I realized.", .3), ("slow", "Even YouTubers.", .36),
 ("n", "So I made one video. It was four seconds long.", .24), ("flat", "This is my toast. Please subscribe.", .34),
 ("n", "Derek watched it.", .24), ("d", "Mid.", .24), ("n", "And he scrolled.", .4), ("slow", "Silence.", .6),
 ("n", "The cameraman put down the camera.", .3), ("cam", "Derek... did you subscribe?", .4), ("d", "Oh no.", .4),
 ("n", "So now I live at Derek's house. And every night, at three A M, I kick open his door.", .2),
 ("yell", "What is up, guys! Welcome back to Derek's bedroom!", .4),
 ("n", "Then the red arrow turned around. It pointed at you.", .4), ("slow", "Wait.", .3), ("slow", "Did you subscribe?", .5),
 ("slow", "Knock.", .34), ("slow", "Knock.", .3)]
out = []
for who, text, gap in L:
    v, sp, g = V[who]
    a, sr = tts.create(text, voice=v, speed=sp, lang="en-gb" if v[0] == "b" else "en-us"); assert sr == SR
    a = np.asarray(a, dtype=np.float32); loud = np.where(np.abs(a) > .012)[0]; a = a[max(0, loud[0] - 500):loud[-1] + 1400]
    a = a / (np.sqrt(np.mean(a[np.abs(a) > .02] ** 2)) + 1e-6) * .11 * g
    if g > 1.2: a = np.tanh(a * 1.9) / 1.35                          # Derek's microphone is always too loud
    a[-240:] *= np.linspace(1, 0, 240); out += [a, np.zeros(int(gap * SR), np.float32)]
x = np.concatenate(out); x *= .95 / max(.95, np.abs(x).max())
p = os.path.join(R, "bounce/clips/like_and_subscribe/audio/vo_raw.wav"); sf.write(p, x, SR); print(round(len(x) / SR, 1), "s")
