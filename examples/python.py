"""Magi 2 through the ImagineArt API: start frame (imagineart-2.0), then image-to-video (magi-2.0).

pip install requests, set IMAGINE_API_KEY, then: python examples/python.py
"""
import os
import sys
import time

import requests

API = "https://api.imagine.art/v1"
KEY = os.environ.get("IMAGINE_API_KEY") or sys.exit("Set IMAGINE_API_KEY (see .env.example)")
HEADERS = {"Authorization": f"Bearer {KEY}"}

FRAME_PROMPT = "Real 35mm film still, eye-level medium shot inside a small old wood-panelled tailor's shop. An old tailor in his early 70s with short grey hair, reading glasses pushed up on his forehead and a neat grey moustache, wearing a white shirt with rolled sleeves and a dark waistcoat, a yellow fabric tape measure around his neck, stands beside a mannequin wearing an unfinished navy suit jacket with white basting stitches, holding the tape across the shoulders. Warm window light from the left, bolts of wool fabric on wooden shelves behind him, a pair of heavy shears on the cutting table. Kodak Portra 400 grain, muted true-to-life colour, real skin texture with pores and age spots, real wool texture. Correct hands with five fingers each. No text, no numbers readable on the tape, no signs, no logos, no watermarks, no CGI sheen, no HDR."
VIDEO_PROMPT = "An old tailor in a small wood-panelled shop measures a suit jacket on a mannequin, then turns his head, looks up at camera and says: 'Measure twice. Cut once. Every time.' Warm window light, natural lip-sync, calm low voice, real 35mm film look, correct hands, locked-off camera. Sound: his voice, the tape measure, faint street outside, no music."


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

clip = generate("video", {"model": "magi-2.0", "input": {"image_url": frame_url, "prompt": VIDEO_PROMPT, "duration": "8"}})
print("video:", clip["videos"][0]["url"])
