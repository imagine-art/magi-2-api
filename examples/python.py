"""Magi 2 through the ImagineArt API: start frame (imagineart-2.0), then image-to-video (magi-2.0-frames).

pip install requests, set IMAGINE_API_KEY, then: python examples/python.py
"""
import os
import sys
import time

import requests

API = "https://api.imagine.art/v1"
KEY = os.environ.get("IMAGINE_API_KEY") or sys.exit("Set IMAGINE_API_KEY (see .env.example)")
HEADERS = {"Authorization": f"Bearer {KEY}"}

FRAME_PROMPT = "Real 35mm film still, locked-off eye-level medium-wide shot of a small corner cafe table by a large window in the early morning. A woman in her early 30s with shoulder-length brown hair, wearing a cream knit sweater, sits at the small round marble table reading a paperback book, a white ceramic cup of coffee beside her. Soft low morning sunlight comes through the window and falls across the table, a quiet city street with parked bicycles softly out of focus outside. Wooden chairs, a simple tiled floor. Kodak Portra 400 grain, muted true-to-life colour, real skin texture with pores, real knit texture. Correct hands with five fingers each. No text, no signs, no logos, no menu boards, no lettering on the window or the book cover, no watermarks, no CGI sheen, no HDR."
VIDEO_PROMPT = "One continuous locked-off take with no cuts, a day passing at a small corner cafe table by the window; the camera, table and chairs never move. Morning: soft sunlight, the woman in the cream sweater reads, closes her book, picks up her book and her coffee cup and carries both away as she walks out of frame to the left. Midday: hard sunlight, a couple walks in from the left, sits, laughs, then stands and walks out to the left. While the table stays empty the daylight slowly warms to golden evening over several seconds. Evening: a man walks in from the left carrying a plain brown paper notebook and a pen, sits, opens the notebook and writes by hand, then closes it and carries it out to the left. The street lamps outside slowly come on. Night: a waiter walks in from the left, wipes the table with a cloth and turns the chair up onto it. Every object and person stays solid and only moves when a hand moves it; nothing appears, vanishes or jumps. Real 35mm film look, correct hands, no text, no logos anywhere. Sound: cafe ambience that changes with the time of day, cups, chairs, a pen on paper, the street outside."


def generate(kind, body):
    r = requests.post(f"{API}/{kind}/generate", json=body, headers=HEADERS, timeout=60)
    r.raise_for_status()
    gen_id = r.json()["data"]["id"]
    while True:
        s = requests.get(f"{API}/generations/{gen_id}/status", headers=HEADERS, timeout=60)
        s.raise_for_status()
        data = s.json()["data"]
        if data["status"] == "completed":
            return data
        if data["status"] == "failed":
            sys.exit(f"generation {gen_id} failed")
        time.sleep(5)


frame = generate("image", {"model": "imagineart-2.0", "input": {"prompt": FRAME_PROMPT, "aspect_ratio": "16:9"}})
frame_url = frame["images"][0]["url"]
print("start frame:", frame_url)

clip = generate("video", {"model": "magi-2.0-frames", "input": {"image_url": frame_url, "prompt": VIDEO_PROMPT, "duration": "20"}})
print("video:", clip["videos"][0]["url"])
