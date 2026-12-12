#!/usr/bin/env bash
# Magi 2 through the ImagineArt API: start frame (imagineart-2.0), then image-to-video (magi-2.0).
# Needs IMAGINE_API_KEY, curl and jq. Run: bash examples/curl.sh
set -euo pipefail
: "${IMAGINE_API_KEY:?Set IMAGINE_API_KEY (see .env.example)}"
API=https://api.imagine.art/v1
FRAME_PROMPT="Real 35mm film still, eye-level medium shot inside a small old wood-panelled tailor's shop. An old tailor in his early 70s with short grey hair, reading glasses pushed up on his forehead and a neat grey moustache, wearing a white shirt with rolled sleeves and a dark waistcoat, a yellow fabric tape measure around his neck, stands beside a mannequin wearing an unfinished navy suit jacket with white basting stitches, holding the tape across the shoulders. Warm window light from the left, bolts of wool fabric on wooden shelves behind him, a pair of heavy shears on the cutting table. Kodak Portra 400 grain, muted true-to-life colour, real skin texture with pores and age spots, real wool texture. Correct hands with five fingers each. No text, no numbers readable on the tape, no signs, no logos, no watermarks, no CGI sheen, no HDR."
VIDEO_PROMPT="An old tailor in a small wood-panelled shop measures a suit jacket on a mannequin, then turns his head, looks up at camera and says: 'Measure twice. Cut once. Every time.' Warm window light, natural lip-sync, calm low voice, real 35mm film look, correct hands, locked-off camera. Sound: his voice, the tape measure, faint street outside, no music."

post() { curl -sf "$API/$1" -H "Authorization: Bearer $IMAGINE_API_KEY" -H "Content-Type: application/json" -d "$2"; }
wait_for() {
  while :; do
    s=$(curl -sf "$API/generations/$1/status" -H "Authorization: Bearer $IMAGINE_API_KEY")
    case $(jq -r .data.status <<<"$s") in
      completed) echo "$s"; return ;;
      failed) echo "generation $1 failed" >&2; exit 1 ;;
    esac
    sleep 5
  done
}

id=$(post image/generate "$(jq -n --arg p "$FRAME_PROMPT" '{model: "imagineart-2.0", input: {prompt: $p, aspect_ratio: "16:9"}}')" | jq -r .data.id)
frame=$(wait_for "$id" | jq -r '.data.images[0].url')
echo "start frame: $frame"

id=$(post video/generate "$(jq -n --arg u "$frame" --arg p "$VIDEO_PROMPT" '{model: "magi-2.0", input: {image_url: $u, prompt: $p, duration: "8"}}')" | jq -r .data.id)
wait_for "$id" | jq -r '.data.videos[0].url'
