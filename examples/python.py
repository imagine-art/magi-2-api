"""Magi 2 through the ImagineArt API: start frame (imagineart-2.0), then image-to-video (magi-2.0-frames).

pip install requests, set IMAGINE_API_KEY, then: python examples/python.py

Optional: MAGI_TIMEOUT (seconds to wait per generation, default 900), MAGI_POLL_INTERVAL (default 5),
IMAGINE_BASE_URL (https, or http on localhost for testing).
"""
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
KEY = os.environ.get("IMAGINE_API_KEY") or sys.exit("Set IMAGINE_API_KEY (see .env.example)")
HEADERS = {"Authorization": f"Bearer {KEY}"}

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


frame = generate("image", {"model": "imagineart-2.0", "input": {"prompt": FRAME_PROMPT, "aspect_ratio": "16:9"}})
frame_url = frame["images"][0]["url"]
print("start frame:", frame_url)

clip = generate("video", {"model": "magi-2.0-frames", "input": {"image_url": frame_url, "prompt": VIDEO_PROMPT, "duration": "20"}})
print("video:", clip["videos"][0]["url"])
