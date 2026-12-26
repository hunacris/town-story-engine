#!/usr/bin/env bash
# Installs everything the Town Story Engine needs on a Linux cloud machine where blender.org and the Microsoft
# voice may be blocked. Uses only the apt mirrors, PyPI and GitHub. Safe to run again.
#
#   bash .claude/skills/inthistown/scripts/install.sh
#
# TOWN_HOME (default ~/.town-story) holds the two Python environments and the blender launcher.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/../../../.." && pwd)"
TOWN_HOME="${TOWN_HOME:-$HOME/.town-story}"
PY="${PYTHON:-python3.13}"          # bpy 5.2 is only built for Python 3.13
BPY_VERSION="${BPY_VERSION:-5.2.6}" # the engine needs Blender 5 (it asks for the engine name BLENDER_EEVEE)

command -v "$PY" >/dev/null || { echo "Python 3.13 is needed ($PY not found)"; exit 1; }

# 1. system libraries: FFmpeg, and the graphics libraries Blender loads even without a screen
SUDO=""; [ "$(id -u)" = 0 ] || SUDO="sudo"
PKGS="libegl1 libgl1 libgl1-mesa-dri libxi6 libxkbcommon0 libxxf86vm1 libxfixes3 libxrender1 libsm6 libice6"
command -v ffmpeg >/dev/null || PKGS="$PKGS ffmpeg"
if ! dpkg -s $PKGS >/dev/null 2>&1; then
    $SUDO apt-get update -q >/dev/null
    $SUDO apt-get install -y -q $PKGS >/dev/null
fi

# 2. the engine's Python packages, plus the offline voice
mkdir -p "$TOWN_HOME"
[ -x "$TOWN_HOME/venv/bin/python" ] || "$PY" -m venv "$TOWN_HOME/venv"
"$TOWN_HOME/venv/bin/pip" install -q --disable-pip-version-check -r "$ROOT/requirements.txt" kokoro-onnx

# 3. Blender, as the Blender Foundation's own "bpy" package, behind a small `blender` launcher
[ -x "$TOWN_HOME/blender-venv/bin/python" ] || "$PY" -m venv "$TOWN_HOME/blender-venv"
"$TOWN_HOME/blender-venv/bin/pip" install -q --disable-pip-version-check "bpy==$BPY_VERSION"
cp "$HERE/blender_shim.py" "$TOWN_HOME/blender_shim.py"
printf '#!/bin/sh\nexec "%s" "%s" "$@"\n' "$TOWN_HOME/blender-venv/bin/python" "$TOWN_HOME/blender_shim.py" \
    > "$TOWN_HOME/blender"
chmod +x "$TOWN_HOME/blender"

# 4. settings.json: this Blender, and the Kokoro voice in place of the Microsoft default (another pick is kept)
"$TOWN_HOME/venv/bin/python" - "$ROOT" "$TOWN_HOME/blender" <<'PYEOF'
import json, os, sys
root, blender = sys.argv[1:]
dst = os.path.join(root, "settings.json")
src = dst if os.path.exists(dst) else os.path.join(root, "settings.example.json")
cfg = json.load(open(src, encoding="utf8"))
cfg["blender"] = blender
voice = cfg.setdefault("voice", {})
if voice.get("provider", "edge") == "edge":
    voice["provider"] = "kokoro"
json.dump(cfg, open(dst, "w", encoding="utf8"), indent=2)
PYEOF

# 5. the project's own check (also downloads the Kokoro voice, about 340 MB, from GitHub)
cd "$ROOT"
"$TOWN_HOME/venv/bin/python" setup_check.py --kokoro
echo "Use this Python for every command:  $TOWN_HOME/venv/bin/python make_video.py ..."
