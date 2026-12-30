"""Magi 2 through the ImagineArt API: start frame (imagineart-2.0), then image-to-video (magi-2.0-frames).

pip install requests, set IMAGINE_API_KEY, then: python examples/python.py
With no options it makes the café example. Use --help to animate your own image or prompt.

Optional: MAGI_TIMEOUT (seconds to wait per generation, default 900), MAGI_POLL_INTERVAL (default 5),
IMAGINE_BASE_URL (https, or http on localhost for testing).
"""
import argparse
import os
import sys
import time
from urllib.parse import urlsplit

import requests

API = (os.environ.get("IMAGINE_BASE_URL") or "https://api.imagine.art/v1").rstrip("/")
url = urlsplit(API)
if url.scheme != "https" and not (url.scheme == "http" and url.hostname in ("localhost", "127.0.0.1")):
    sys.exit("IMAGINE_BASE_URL must use https: every request sends your API key to it")
TIMEOUT = float(os.environ.get("MAGI_TIMEOUT") or 900)
POLL_INTERVAL = float(os.environ.get("MAGI_POLL_INTERVAL") or 5)
ASPECT_RATIOS = ["16:9", "9:16", "1:1", "4:3", "3:4", "21:9"]
HEADERS = {}

FRAME_PROMPT = "Real 35mm film still, locked-off eye-level medium-wide shot of a small corner cafe table by a large window in the early morning. A woman in her early 30s with shoulder-length brown hair, wearing a cream knit sweater, sits at the small round marble table reading a paperback book, a white ceramic cup of coffee beside her. Soft low morning sunlight comes through the window and falls across the table, a quiet city street with parked bicycles softly out of focus outside. Wooden chairs, a simple tiled floor. Kodak Portra 400 grain, muted true-to-life colour, real skin texture with pores, real knit texture. Correct hands with five fingers each. No text, no signs, no logos, no menu boards, no lettering on the window or the book cover, no watermarks, no CGI sheen, no HDR."
VIDEO_PROMPT = "One continuous locked-off take with no cuts, a day passing at a small corner cafe table by the window; the camera, table and chairs never move. Morning: soft sunlight, the woman in the cream sweater reads, closes her book, picks up her book and her coffee cup and carries both away as she walks out of frame to the left. Midday: hard sunlight, a couple walks in from the left, sits, laughs, then stands and walks out to the left. While the table stays empty the daylight slowly warms to golden evening over several seconds. Evening: a man walks in from the left carrying a plain brown paper notebook and a pen, sits, opens the notebook and writes by hand, then closes it and carries it out to the left. The street lamps outside slowly come on. Night: a waiter walks in from the left, wipes the table with a cloth and turns the chair up onto it. Every object and person stays solid and only moves when a hand moves it; nothing appears, vanishes or jumps. Real 35mm film look, correct hands, no text, no logos anywhere. Sound: cafe ambience that changes with the time of day, cups, chairs, a pen on paper, the street outside."


def error_message(response):
    """The API's own explanation of a failed request, when it sent one."""
    try:
        body = response.json()
        detail = body.get("message") or body.get("error")
    except (ValueError, AttributeError):
        detail = None
    return f"HTTP {response.status_code}: {detail or response.reason}"


def submit(kind, body):
    """Starts a generation and returns its id.

    A POST that reached the server may already have started (and charged for) a job, so only a 429,
    which is rejected before any work is done, is sent again.
    """
    deadline = time.monotonic() + TIMEOUT
    while True:
        try:
            r = requests.post(f"{API}/{kind}/generate", json=body, headers=HEADERS, timeout=60)
        except requests.RequestException as e:
            sys.exit(f"{kind} request got no answer ({e}). It may still have started: check your history before rerunning.")
        if r.status_code == 429 and time.monotonic() + POLL_INTERVAL < deadline:
            time.sleep(POLL_INTERVAL)
            continue
        if not r.ok:
            sys.exit(f"{kind} request failed. {error_message(r)}")
        return r.json()["data"]["id"]


def wait_for(gen_id):
    """Polls until the generation completes. Network errors, 429 and 5xx are retried until TIMEOUT."""
    status_url = f"{API}/generations/{gen_id}/status"
    deadline = time.monotonic() + TIMEOUT
    while True:
        remaining = deadline - time.monotonic()
        try:
            r = requests.get(status_url, headers=HEADERS, timeout=max(1, min(60, remaining)))
            if r.ok:
                data = r.json()["data"]
                if data["status"] == "completed":
                    return data
                if data["status"] == "failed":
                    sys.exit(f"generation {gen_id} failed")
            elif r.status_code != 429 and r.status_code < 500:
                sys.exit(f"status check for {gen_id} failed. {error_message(r)}")
        except (requests.RequestException, ValueError) as e:
            print(f"status check failed, retrying: {e}", file=sys.stderr)
        if time.monotonic() + POLL_INTERVAL >= deadline:
            sys.exit(f"gave up after {TIMEOUT:g} s. The job may still finish: GET {status_url}")
        time.sleep(POLL_INTERVAL)


def generate(kind, body):
    gen_id = submit(kind, body)
    print(f"{kind} generation id: {gen_id}", file=sys.stderr)
    return wait_for(gen_id)


def parse_args():
    """Checks every input before the first request, so a bad value never costs a paid start frame."""
    p = argparse.ArgumentParser(description="Make a Magi 2 clip through the ImagineArt API.")
    p.add_argument("--prompt", help="video prompt, up to 2,000 characters")
    start = p.add_mutually_exclusive_group()
    start.add_argument("--image", metavar="URL", help="animate your own start image (no start frame is generated)")
    start.add_argument("--frame-prompt", metavar="TEXT", help="prompt for a new start frame")
    start.add_argument("--text-to-video", action="store_true", help="no start image (model magi-2.0)")
    p.add_argument("--end-image", metavar="URL", help="image the clip should end on")
    p.add_argument("--duration", type=int, help="seconds, 4 to 30 (default: 20)")
    p.add_argument("--aspect-ratio", choices=ASPECT_RATIOS)
    p.add_argument("--no-audio", action="store_true", help="make a silent clip")
    p.add_argument("--resume", metavar="ID", help="wait for a video job you already submitted")
    p.add_argument("--download", metavar="FILE", help="save the clip to this new file")
    args = p.parse_args()

    if args.download and os.path.exists(args.download):
        p.error(f"{args.download} already exists")
    if args.download and not os.path.isdir(os.path.dirname(args.download) or "."):
        p.error(f"there is no folder to save {args.download} in")
    if args.resume:
        others = (args.prompt, args.image, args.frame_prompt, args.text_to_video, args.end_image, args.no_audio,
                  args.aspect_ratio, args.duration)
        if any(v not in (None, False) for v in others):
            p.error("--resume only combines with --download")
        return args
    args.duration = 20 if args.duration is None else args.duration
    if not 4 <= args.duration <= 30:
        p.error("--duration must be from 4 to 30")
    for name in ("prompt", "frame_prompt"):
        value = getattr(args, name)
        if value is not None and not 1 <= len(value) <= 2000:
            p.error(f"--{name.replace('_', '-')} must be 1 to 2,000 characters")
    for name in ("image", "end_image"):
        value = getattr(args, name)
        if value is not None and not (value.startswith(("https://", "http://")) and len(value) <= 2048):
            p.error(f"--{name.replace('_', '-')} must be an http(s) URL of up to 2,048 characters")
    if args.text_to_video and args.end_image:
        p.error("--end-image needs a start image, so it cannot be used with --text-to-video")
    custom_start = args.image or args.frame_prompt or args.text_to_video
    if bool(custom_start) != bool(args.prompt):
        p.error("--prompt goes together with --image, --frame-prompt or --text-to-video")
    return args


def make_clip(args):
    model, inputs = "magi-2.0", {"prompt": args.prompt or VIDEO_PROMPT, "duration": str(args.duration)}
    if args.aspect_ratio:
        inputs["aspect_ratio"] = args.aspect_ratio
    if args.no_audio:
        inputs["generate_audio"] = False
    if not args.text_to_video:
        model = "magi-2.0-frames"
        if args.end_image:
            inputs["end_image_url"] = args.end_image
        inputs["image_url"] = args.image
        if not args.image:
            frame_inputs = {"prompt": args.frame_prompt or FRAME_PROMPT, "aspect_ratio": args.aspect_ratio or "16:9"}
            frame = generate("image", {"model": "imagineart-2.0", "input": frame_inputs})
            inputs["image_url"] = frame["images"][0]["url"]
            print("start frame:", inputs["image_url"])
    return generate("video", {"model": model, "input": inputs})


def download(url, path):
    """Saves the clip. The signed URL needs no key, so none is sent to the file host."""
    with requests.get(url, stream=True, timeout=60) as r:
        r.raise_for_status()
        with open(path, "xb") as f:
            try:
                for chunk in r.iter_content(1 << 16):
                    f.write(chunk)
            except BaseException:
                os.remove(path)  # half a file would block the next attempt
                raise


def main():
    args = parse_args()
    key = os.environ.get("IMAGINE_API_KEY") or sys.exit("Set IMAGINE_API_KEY (see .env.example)")
    HEADERS["Authorization"] = f"Bearer {key}"
    clip = wait_for(args.resume) if args.resume else make_clip(args)
    if not clip.get("videos"):
        sys.exit("that job has no video: --resume needs a video generation id")
    url = clip["videos"][0]["url"]
    print("video:", url)
    if args.download:
        download(url, args.download)
        print("saved:", args.download)


if __name__ == "__main__":
    main()
