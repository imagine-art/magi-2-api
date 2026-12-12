#!/usr/bin/env bash
# Magi 2 through the ImagineArt API: start frame (imagineart-2.0), then image-to-video (magi-2.0).
# Needs IMAGINE_API_KEY, curl and jq. Run: bash examples/curl.sh
set -euo pipefail
: "${IMAGINE_API_KEY:?Set IMAGINE_API_KEY (see .env.example)}"
API=https://api.imagine.art/v1
FRAME_PROMPT="Low side-angle chase shot of one rider on a vintage red motorcycle speeding along a wet coastal cliff road at dawn, the whole bike in frame, spray kicking off the tires, the sea and rocks far below on the right, soft dawn light through clouds, motion blur on the road, cinematic photo"
VIDEO_PROMPT="Single continuous take. 0-3s: low tracking shot racing beside a vintage red motorcycle on a wet coastal cliff road at dawn, spray kicking off the tires. 3-7s: the camera rises over the rider as the road bends and the sea opens up below, waves exploding against the rocks. 7-10s: the rider leans into the turn as the sun breaks through the clouds. Sound: engine roar rising and falling, rushing wind, distant surf. No music."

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

id=$(post video/generate "$(jq -n --arg u "$frame" --arg p "$VIDEO_PROMPT" '{model: "magi-2.0", input: {image_url: $u, prompt: $p, duration: "10"}}')" | jq -r .data.id)
wait_for "$id" | jq -r '.data.videos[0].url'
