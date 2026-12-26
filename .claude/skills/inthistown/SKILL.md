---
name: inthistown
description: One command from idea to finished video. "/inthistown <idea>" installs whatever is missing, writes the script, picks characters, stages, voices, checks, renders and sends an "In this town..." Short without stopping for approval. Use when the user types /inthistown, with or without an idea or script. Also covers setup on a Linux cloud machine where blender.org or the Microsoft voice is blocked.
argument-hint: <your idea, or a full script>
---

# /inthistown: idea in, finished video out

The user's idea: $ARGUMENTS

**Do the whole job in one go.** Typing the command is the go-ahead for every step below: don't ask them to approve
the script, the cast, the voice or the preview. This replaces the "wait for a yes" steps in `make-town-video` and
`town-story-scripts`; everything else in those skills still applies. Make sensible choices and say what you picked.
Talk the way CLAUDE.md says: short, friendly, no jargon.

- **An idea:** write the script yourself. A half-idea is fine ("nose grows when you lie"): turn it into a rule.
- **A full script:** use it word for word.
- **Nothing given:** give **ten hilarious, niche ideas**, numbered, one or two short lines each, and let them pick a
  number. This is the only question to ask; once they pick, do the whole job.
  - Niche means oddly specific, everyday things people recognise but nobody makes videos about (the one squeaky
    cafeteria chair, a group project, "seen" messages), not the usual lying / lava / wishes rules.
  - Each idea: the rule, plus the funniest thing it causes. It must be something the engine can show (its places,
    characters and actions). Fresh ideas every time: skip any in `bounce/clips/` or already pitched in this chat.
- **Extras in the message** (length, voice, characters, an attached voice recording): follow them.

## 1. Get ready

Linux: if `settings.json` or `~/.town-story/blender` is missing and `python setup_check.py` does not already say ALL
READY, run `bash .claude/skills/inthistown/scripts/install.sh`. Windows or Mac: use the `setup` skill.

Below, `PY` is `~/.town-story/venv/bin/python` (or whichever Python passed the check).

## 2. Script

Write it with `town-story-scripts` (hook, second rule, ending, its checklist). Length: what they asked for; otherwise
**1 minute, about 250 words**. Show them the title and
script in your message, then keep going. Pick a short folder name (`nose_grows`) that is not already in
`bounce/clips/`.

## 3. Stage it

Follow `make-town-video` steps 2 and 3: read `bounce/STORY_PIPELINE.md` and the top of `bounce/tools/plan_story.py`,
run `PY make_video.py new <name> --text "..."`, then fill in every beat of `plan.json`.

Facing: yaw 0 looks at the camera, **negative yaw turns toward +x, positive toward -x**. For two people talking, the
one at -x needs a negative yaw and the one at +x a positive one (for example -45 and 45). The other way round, they
face away from each other. If one of them falls, about 7 studs between them avoids an overlap.

## 4. Voice

If they attached a recording, save it as `bounce/clips/<name>/audio/vo_raw.mp3` (or `.wav`) and make `script.txt`
match the words in it. Otherwise the voice in `settings.json` is used. Then:

```
PY make_video.py voice <name> --target <seconds>
```

## 5. Check, then look

1. `PY make_video.py check <name>`: fix everything until it says 0 problems.
2. `PY .claude/skills/inthistown/scripts/stills.py <name>`: draws small test pictures of every shot. **Look at
   `bounce/clips/<name>/stills/sheet.jpg`.** Faces visible, nobody blocked or cut off, right place, the thing the line
   names is on screen. `check` misses some of this (a body twisted by `point` can show the back of the head and pass).
3. Fix, and repeat both until both are clean. `--beats 2,3` redraws only those beats.

## 6. Draw the video

Tell them how long it will take, then run it in the background:

- **No graphics card:** `PY make_video.py preview <name>` (540x960). With 4 processor cores that is about 5 seconds a
  frame, 24 frames a second: about 2 hours for 1 minute of video. Do full size only if they ask; it takes far longer.
- **Graphics card:** `PY make_video.py final <name>` (1080x1920).

## 7. Look again and send

Look at the new `bounce/clips/<name>/sheet_*.jpg`. If a scene is wrong, fix it before sending. Then send
`bounce/clips/<name>/out.mp4` and `plan.json` (cloud machines are temporary). Give the title, the size, and anything
that is still not perfect. You can't hear audio, so ask them to listen.

## Good to know

| part on Linux | how | why not the usual way |
|---|---|---|
| Blender 5.2.6 | the official `bpy` package from PyPI behind a small `blender` launcher | download.blender.org can be blocked; Ubuntu's own Blender is too old |
| voice | Kokoro, offline, downloaded from GitHub | the Microsoft voice's site can be blocked |

- The installer needs Python 3.13 and only reaches the apt mirrors, PyPI and GitHub.
- `make_video.py demo` copies its plan from `examples/demo` every time, so edits to the demo's plan are lost.
- `EGL_BAD_MATCH` lines are harmless on a machine with no graphics card.
