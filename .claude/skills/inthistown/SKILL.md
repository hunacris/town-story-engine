---
name: inthistown
description: Install and run the Town Story Engine on a Linux cloud machine (Claude Code on the web, a container, any headless box) with no graphics card, where blender.org or the Microsoft voice is blocked. Use when setting up "In this town" videos in a cloud session, when the normal setup skill can't download Blender or make a voice, or when the user says "inthistown".
---

# In this town: cloud setup and first video

For a Windows PC or Mac, use the `setup` skill instead. This one is for Linux cloud machines. Talk to the user the
way CLAUDE.md says: short, friendly, no jargon.

## 1. Install

```
bash .claude/skills/inthistown/scripts/install.sh
```

It needs Python 3.13 and only reaches the apt mirrors, PyPI and GitHub. It is done when it prints **ALL READY**.

| part | how | why not the usual way |
|---|---|---|
| Python packages | `requirements.txt` + `kokoro-onnx` in `~/.town-story/venv` | keeps the system Python clean |
| Blender 5.2.6 | the official `bpy` package from PyPI, with a small `blender` launcher | download.blender.org can be blocked; Ubuntu's own Blender is 4.0, too old |
| voice | Kokoro (offline; model comes from GitHub) | the Microsoft voice needs speech.platform.bing.com, which can be blocked |

`settings.json` gets the launcher's path and the Kokoro voice. A voice other than the Microsoft default is kept.
The launcher only knows `-b`, `--factory-startup`, `--python`, `--python-expr` and `--version`: enough for this engine.

## 2. Test video

```
~/.town-story/venv/bin/python make_video.py demo
```

Run it in the background. With 4 processor cores and no graphics card, a 540x960 frame takes about 5 seconds overall:
the 12-second demo (285 frames) takes about 25 minutes, not the 1-5 minutes it prints. Tell the user that up front.
Full 1080x1920 is far slower; suggest a computer with a graphics card for finals.

`demo` copies `examples/demo/plan.json` over `bounce/clips/demo/plan.json` every time, so edits there are lost.

## 3. Look before you render, and before you send

`make_video.py check` saying 0 problems is not proof. It reads which way a body faces, not the twist added by actions
such as `point`, so a character can show the back of the head and still pass. Before a long render:

1. Bake one beat (N = beat number from 0):
   `SEG=N ~/.town-story/venv/bin/python bounce/run.py bounce/clips/<name>/story.py --fps 24 --curves --out /tmp/beatN`
2. Draw single frames of it (F = frame number from 1):
   `~/.town-story/blender -b --python bounce/render/blender_render.py -- /tmp/beatN/bake.json /tmp/beatN/f --res 270x480 --samples 4 --blur 0.0 --dof 0 --frames F-F`
3. Look at the pictures. Then run `check` again after any change.

Facing: yaw 0 looks at the camera, **negative yaw turns toward +x, positive toward -x**. For two people talking, the
one at -x needs a negative yaw and the one at +x a positive yaw (for example -45 and 45). The other way round, they
face away from each other. If one of them falls, about 7 studs between them avoids an overlap.

## 4. The user's own voiceover

Put it at `bounce/clips/<name>/audio/vo_raw.mp3` (or `.wav`; remove any other `vo_raw.*`), with `script.txt` holding
the words it says. Then run `voice`, `check` and `preview`. New timing means every scene is drawn again.

## 5. Finish

Cloud machines are temporary: send the user `bounce/clips/<name>/out.mp4` and `plan.json` when done. You can't hear
audio, so ask them to listen to it.
