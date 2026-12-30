#!/usr/bin/env bash
# Magi 2 through the ImagineArt API: start frame (imagineart-2.0), then image-to-video (magi-2.0-frames).
# Needs IMAGINE_API_KEY, curl (7.55+) and jq. Run: bash examples/curl.sh
# Optional: MAGI_TIMEOUT (seconds to wait per generation, default 900), MAGI_POLL_INTERVAL (default 5),
# IMAGINE_BASE_URL (https, or http on localhost for testing).
set -euo pipefail
: "${IMAGINE_API_KEY:?Set IMAGINE_API_KEY (see .env.example)}"
API=${IMAGINE_BASE_URL:-https://api.imagine.art/v1}
API=${API%/}
TIMEOUT=${MAGI_TIMEOUT:-900}
POLL_INTERVAL=${MAGI_POLL_INTERVAL:-5}
die() { echo "$*" >&2; exit 1; }
[[ $API =~ ^https:// || $API =~ ^http://(localhost|127\.0\.0\.1)(:[0-9]+)?(/|$) ]] ||
  die "IMAGINE_BASE_URL must use https: every request sends your API key to it"
FRAME_PROMPT="Real 35mm film still, locked-off eye-level medium-wide shot of a small corner cafe table by a large window in the early morning. A woman in her early 30s with shoulder-length brown hair, wearing a cream knit sweater, sits at the small round marble table reading a paperback book, a white ceramic cup of coffee beside her. Soft low morning sunlight comes through the window and falls across the table, a quiet city street with parked bicycles softly out of focus outside. Wooden chairs, a simple tiled floor. Kodak Portra 400 grain, muted true-to-life colour, real skin texture with pores, real knit texture. Correct hands with five fingers each. No text, no signs, no logos, no menu boards, no lettering on the window or the book cover, no watermarks, no CGI sheen, no HDR."
VIDEO_PROMPT="One continuous locked-off take with no cuts, a day passing at a small corner cafe table by the window; the camera, table and chairs never move. Morning: soft sunlight, the woman in the cream sweater reads, closes her book, picks up her book and her coffee cup and carries both away as she walks out of frame to the left. Midday: hard sunlight, a couple walks in from the left, sits, laughs, then stands and walks out to the left. While the table stays empty the daylight slowly warms to golden evening over several seconds. Evening: a man walks in from the left carrying a plain brown paper notebook and a pen, sits, opens the notebook and writes by hand, then closes it and carries it out to the left. The street lamps outside slowly come on. Night: a waiter walks in from the left, wipes the table with a cloth and turns the chair up onto it. Every object and person stays solid and only moves when a hand moves it; nothing appears, vanishes or jumps. Real 35mm film look, correct hands, no text, no logos anywhere. Sound: cafe ambience that changes with the time of day, cups, chairs, a pen on paper, the street outside."

# Sets CODE (000 when there was no answer) and BODY. The key goes in on stdin, so it stays out of `ps`.
request() {
  local out
  out=$(printf 'Authorization: Bearer %s\n' "$IMAGINE_API_KEY" |
    curl -sS --connect-timeout 10 --max-time 60 -H @- -w '\n%{http_code}' "$@") || out=$'\n000'
  CODE=${out##*$'\n'}
  BODY=${out%$'\n'*}
}
api_error() { echo "HTTP $CODE: $(jq -r '.message // .error // empty' <<<"$BODY" 2>/dev/null || true)"; }

# Starts a generation and prints its id. A POST that reached the server may already have started
# (and charged for) a job, so only a 429, which is rejected before any work is done, is sent again.
post() {
  local end=$((SECONDS + TIMEOUT)) id
  while :; do
    request "$API/$1" -H "Content-Type: application/json" -d "$2"
    case $CODE in
      2??) break ;;
      429) ((SECONDS < end)) || die "$1 is still rate limited after ${TIMEOUT}s"; sleep "$POLL_INTERVAL" ;;
      000) die "$1 got no answer. It may still have started: check your history before rerunning." ;;
      *) die "$1 failed. $(api_error)" ;;
    esac
  done
  id=$(jq -er .data.id <<<"$BODY") || die "$1 returned no generation id"
  echo "${1%/generate} generation id: $id" >&2
  echo "$id"
}

# Polls until the generation completes. No answer, 429 and 5xx are retried until TIMEOUT.
wait_for() {
  local url="$API/generations/$1/status" end=$((SECONDS + TIMEOUT))
  while :; do
    request "$url"
    case $CODE in
      2??)
        case $(jq -r .data.status <<<"$BODY" 2>/dev/null || true) in
          completed) echo "$BODY"; return ;;
          failed) die "generation $1 failed" ;;
        esac ;;
      000 | 429 | 5??) echo "status check failed (HTTP $CODE), retrying" >&2 ;;
      *) die "status check for $1 failed. $(api_error)" ;;
    esac
    ((SECONDS < end)) || die "gave up after ${TIMEOUT}s. The job may still finish: GET $url"
    sleep "$POLL_INTERVAL"
  done
}

id=$(post image/generate "$(jq -n --arg p "$FRAME_PROMPT" '{model: "imagineart-2.0", input: {prompt: $p, aspect_ratio: "16:9"}}')")
frame=$(wait_for "$id" | jq -r '.data.images[0].url')
echo "start frame: $frame"

id=$(post video/generate "$(jq -n --arg u "$frame" --arg p "$VIDEO_PROMPT" '{model: "magi-2.0-frames", input: {image_url: $u, prompt: $p, duration: "20"}}')")
wait_for "$id" | jq -r '.data.videos[0].url'
