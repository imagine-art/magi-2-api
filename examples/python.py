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

FRAME_PROMPT = "Low side-angle chase shot of one rider on a vintage red motorcycle speeding along a wet coastal cliff road at dawn, the whole bike in frame, spray kicking off the tires, the sea and rocks far below on the right, soft dawn light through clouds, motion blur on the road, cinematic photo"
VIDEO_PROMPT = "Single continuous take. 0-3s: low tracking shot racing beside a vintage red motorcycle on a wet coastal cliff road at dawn, spray kicking off the tires. 3-7s: the camera rises over the rider as the road bends and the sea opens up below, waves exploding against the rocks. 7-10s: the rider leans into the turn as the sun breaks through the clouds. Sound: engine roar rising and falling, rushing wind, distant surf. No music."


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

clip = generate("video", {"model": "magi-2.0", "input": {"image_url": frame_url, "prompt": VIDEO_PROMPT, "duration": "10"}})
print("video:", clip["videos"][0]["url"])
