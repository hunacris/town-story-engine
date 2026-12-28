"""Draw a few small test pictures of every shot, before the long render.

    <venv python> .claude/skills/inthistown/scripts/stills.py <name> [--beats 2,3]

For each beat: one picture just after every camera cut and one at the end of that shot, joined into
bounce/clips/<name>/stills/sheet.jpg (one row per beat, in time order). Look at the sheet: the `check` command cannot
see everything, for example a body twisted away from the camera by `point`.
"""
import argparse
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
B = os.path.join(ROOT, "bounce")
sys.path[:0] = [ROOT] + [os.path.join(B, d) for d in ("core", "moves", "camera", "tools")]
import make_video  # noqa: E402
import settings  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

FPS = 24
W, H = 270, 480


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("--beats", help="only these beats, counted from 0, e.g. 2,3")
    ap.add_argument("--out", default="stills", help="folder inside the clip (so two batches do not overwrite each other)")
    a = ap.parse_args()
    clip = make_video.clip_dir(a.name)
    out = os.path.join(clip, a.out)
    shutil.rmtree(out, ignore_errors=True)
    blender = settings.blender_exe()
    story = make_video._story(clip)
    beats = [int(b) for b in a.beats.split(",")] if a.beats else range(len(story.SEGMENTS))
    jobs, rows = [], []
    for i in beats:
        d = os.path.join(out, str(i))
        env = dict(os.environ, SEG=str(i))
        subprocess.run([sys.executable, os.path.join(B, "run.py"), os.path.join(clip, "story.py"), "--fps", str(FPS),
                        "--curves", "--out", d], env=env, check=True, stdout=subprocess.DEVNULL)
        os.environ["SEG"] = str(i)
        S = story.build(i)
        last = max(1, int(S.duration * FPS))
        cuts = sorted(c[0] for c in S.cuts) + [S.duration]
        frames = set()
        for c0, c1 in zip(cuts, cuts[1:]):
            for t in (c0 + min(0.15, (c1 - c0) / 3), c1 - 0.1):
                frames.add(max(1, min(last, int(t * FPS) + 1)))
        rows.append((i, sorted(frames)))
        jobs += [(d, f) for f in sorted(frames)]

    def draw(job):
        d, f = job
        r = subprocess.run([blender, "-b", "--python", os.path.join(B, "render", "blender_render.py"), "--",
                            os.path.join(d, "bake.json"), os.path.join(d, "f"), "--res", "%dx%d" % (W, H),
                            "--samples", "4", "--blur", "0.0", "--dof", "0", "--frames", "%d-%d" % (f, f)],
                           capture_output=True, text=True)
        if "RENDERED" not in r.stdout:
            print(r.stdout[-1500:], r.stderr[-1500:])
            return False
        return True

    with ThreadPoolExecutor(min(4, os.cpu_count() or 1)) as ex:
        if not all(list(ex.map(draw, jobs))):
            sys.exit("a test picture failed")
    sheet = Image.new("RGB", (W * max(len(fs) for _, fs in rows), H * len(rows)), "white")
    pen = ImageDraw.Draw(sheet)
    for r, (i, fs) in enumerate(rows):
        for c, f in enumerate(fs):
            sheet.paste(Image.open(os.path.join(out, str(i), "f", "%04d.png" % f)).convert("RGB"), (c * W, r * H))
            pen.rectangle((c * W, r * H, c * W + 130, r * H + 14), fill="black")
            pen.text((c * W + 4, r * H + 1), "beat %d  %.2fs" % (i, (f - 1) / FPS), fill="white")
    path = os.path.join(out, "sheet.jpg")
    sheet.save(path, quality=85)
    print("%d pictures -> %s" % (len(jobs), path))


if __name__ == "__main__":
    main()
