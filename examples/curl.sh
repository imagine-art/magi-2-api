#!/usr/bin/env bash
# Magi 2 through the ImagineArt API: start frame (imagineart-2.0), then image-to-video (magi-2.0-frames).
# Needs IMAGINE_API_KEY, curl (7.55+) and jq. Run: bash examples/curl.sh
# With no options it makes the café example. Use --help to animate your own image or prompt.
# Optional: MAGI_TIMEOUT (seconds to wait per generation, default 900), MAGI_POLL_INTERVAL (default 5),
# IMAGINE_BASE_URL (https, or http on localhost for testing).
set -euo pipefail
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

usage() {
  cat <<'EOF'
Usage: bash examples/curl.sh [options]
  --prompt TEXT         video prompt, up to 2,000 characters
  --image URL           animate your own start image (no start frame is generated)
  --frame-prompt TEXT   prompt for a new start frame
  --text-to-video       no start image (model magi-2.0)
  --end-image URL       image the clip should end on
  --duration SECONDS    4 to 30 (default: 20)
  --aspect-ratio RATIO  16:9, 9:16, 1:1, 4:3, 3:4 or 21:9
  --no-audio            make a silent clip
  --resume ID           wait for a video job you already submitted
  --download FILE       save the clip to this new file
EOF
}

# Every input is checked before the first request, so a bad value never costs a paid start frame.
prompt='' image='' frame_prompt='' text_to_video='' end_image='' duration='' aspect='' no_audio='' resume='' download=''
while (($#)); do
  case $1 in
    -h | --help) usage; exit 0 ;;
    --text-to-video) text_to_video=1; shift; continue ;;
    --no-audio) no_audio=1; shift; continue ;;
    --prompt | --image | --frame-prompt | --end-image | --duration | --aspect-ratio | --resume | --download)
      [[ $# -ge 2 && -n $2 ]] || die "$1 needs a value" ;;
    *) die "unknown option $1 (see --help)" ;;
  esac
  name=${1#--}
  case $name in
    aspect-ratio) aspect=$2 ;;
    *) printf -v "${name//-/_}" '%s' "$2" ;;
  esac
  shift 2
done

[[ -z $download || ! -e $download ]] || die "$download already exists"
[[ -z $download || -d $(dirname -- "$download") ]] || die "there is no folder to save $download in"
if [[ -n $resume ]]; then
  [[ -z $prompt$image$frame_prompt$text_to_video$end_image$duration$aspect$no_audio ]] ||
    die "--resume only combines with --download"
else
  duration=${duration:-20}
  [[ $duration =~ ^([4-9]|[12][0-9]|30)$ ]] || die "--duration must be from 4 to 30"
  [[ -z $aspect || $aspect =~ ^(16:9|9:16|1:1|4:3|3:4|21:9)$ ]] || die "--aspect-ratio $aspect is not supported (see --help)"
  for text in "$prompt" "$frame_prompt"; do
    [[ $(jq -rn --arg s "$text" '$s | length') -le 2000 ]] || die "prompts must be 1 to 2,000 characters"
  done
  for url in "$image" "$end_image"; do
    [[ -z $url || ($url =~ ^https?:// && ${#url} -le 2048) ]] || die "images must be http(s) URLs of up to 2,048 characters"
  done
  starts=0
  for start in "$image" "$frame_prompt" "$text_to_video"; do [[ -z $start ]] || starts=$((starts + 1)); done
  ((starts <= 1)) || die "use only one of --image, --frame-prompt and --text-to-video"
  [[ -z $text_to_video || -z $end_image ]] || die "--end-image needs a start image, so it cannot be used with --text-to-video"
  [[ $((starts > 0)) == $((${#prompt} > 0)) ]] || die "--prompt goes together with --image, --frame-prompt or --text-to-video"
fi
: "${IMAGINE_API_KEY:?Set IMAGINE_API_KEY (see .env.example)}"

if [[ -n $resume ]]; then
  id=$resume
else
  if [[ -z $image && -z $text_to_video ]]; then
    body=$(jq -n --arg p "${frame_prompt:-$FRAME_PROMPT}" --arg a "${aspect:-16:9}" \
      '{model: "imagineart-2.0", input: {prompt: $p, aspect_ratio: $a}}')
    id=$(post image/generate "$body")
    image=$(wait_for "$id" | jq -r '.data.images[0].url')
    echo "start frame: $image"
  fi
  body=$(jq -n --arg p "${prompt:-$VIDEO_PROMPT}" --arg d "$duration" --arg u "$image" --arg e "$end_image" \
    --arg a "$aspect" --arg mute "$no_audio" '
    {model: (if $u == "" then "magi-2.0" else "magi-2.0-frames" end), input: ({prompt: $p, duration: $d}
      + (if $u == "" then {} else {image_url: $u} end)
      + (if $e == "" then {} else {end_image_url: $e} end)
      + (if $a == "" then {} else {aspect_ratio: $a} end)
      + (if $mute == "" then {} else {generate_audio: false} end))}')
  id=$(post video/generate "$body")
fi

video=$(wait_for "$id" | jq -r '.data.videos[0].url // empty')
[[ -n $video ]] || die "that job has no video: --resume needs a video generation id"
echo "$video"
if [[ -n $download ]]; then
  # The signed URL needs no key, so none is sent to the file host.
  curl -sSfL --connect-timeout 10 -o "$download" "$video" ||
    { rm -f "$download"; die "download failed, the clip is still at $video"; }
  echo "saved: $download" >&2
fi
