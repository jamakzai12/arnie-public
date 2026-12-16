#!/usr/bin/env bash
# Renders the guide diagrams and social images with headless Chrome.
# Needs google-chrome and python3 with Pillow (pip install pillow).
# Run from the repo root: bash assets/render/render.sh
set -euo pipefail
cd "$(dirname "$0")"
ROOT="$(cd ../.. && pwd)"
TMP="$(mktemp -d)"

shot() { # html out width height scale
  rm -f "$2"
  # headless Chrome can stay open after writing the screenshot, so cap each run
  timeout 25 google-chrome --headless=new --no-sandbox --disable-gpu --hide-scrollbars \
    --no-first-run --user-data-dir="$TMP/profile" \
    --force-device-scale-factor="$5" --window-size="$3,$4" \
    --screenshot="$2" "file://$PWD/$1" >/dev/null 2>&1 || true
  test -s "$2" || { echo "render failed: $1" >&2; exit 1; }
}

trim() { # crop white space below the content, keep a bottom margin
  python3 - "$1" "$2" <<'PY'
import sys
from PIL import Image, ImageChops
img = Image.open(sys.argv[1]).convert("RGB")
bg = Image.new("RGB", img.size, (255, 255, 255))
box = ImageChops.difference(img, bg).getbbox()
bottom = min(img.height, box[3] + 48)
img.crop((0, 0, img.width, bottom)).save(sys.argv[2], optimize=True)
PY
}

for pair in system-map:agent-setup draft-flow:agent-setup warmup-to-outreach:linkedin-outreach-system; do
  name="${pair%%:*}"; dir="${pair##*:}"
  shot "$name.html" "$TMP/$name.png" 800 2400 2
  trim "$TMP/$name.png" "$ROOT/$dir/$name.png"
done

shot agent-setup-post.html "$ROOT/agent-setup/post-image.png" 1600 900 1
shot linkedin-post.html "$ROOT/linkedin-outreach-system/post-image.png" 1600 900 1
rm -rf "$TMP"
echo done
