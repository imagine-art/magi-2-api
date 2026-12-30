<sub>Last updated 2026-12-12</sub>

# Magi 2 API (MAGI-2 API, Magi 2.0, Sand AI Magi-2)

**TL;DR:** Magi 2 is Sand AI's video model for long single takes. Through the ImagineArt API it animates one start image into a 4 to 30 second 1080p clip, with sound. ImagineArt's Magi 2 price is being confirmed.

[![GitHub stars](https://img.shields.io/github/stars/imagine-art/magi-2-api?style=flat&label=stars)](https://github.com/imagine-art/magi-2-api) [![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](./LICENSE) [![Powered by ImagineArt](https://img.shields.io/badge/Powered_by-ImagineArt-111111)](https://platform.imagine.art/models/sandai/magi-2.0?utm_source=github&utm_medium=repo&utm_campaign=magi-2-api&utm_content=badge)

<p align="center"><img src="./assets/hero.gif" width="800" alt="Magi 2 API example clip: one café table by the window from morning to night in a single take"></p>

<p align="center"><a href="./assets/clips/hero.mp4">▶ Watch with sound</a> · <a href="https://platform.imagine.art/models/sandai/magi-2.0?utm_source=github&utm_medium=repo&utm_campaign=magi-2-api&utm_content=hero">Try Magi 2 on ImagineArt</a></p>

If this page saved you time, a ⭐ helps other developers find it.

## Magi 2 API price

Checked 2026-12-12 on each provider's own model page, image-to-video, US dollars.

| Clip | ImagineArt | fal | Replicate | Higgsfield | muapi |
|---|---|---|---|---|---|
| 5 s, 1080p | being confirmed | $0.50 | – | $0.40 | $0.50 |
| 10 s, 1080p | being confirmed | $1.00 | – | $0.80 | $1.00 |

ImagineArt's Magi 2 price is being confirmed and will be added here. Replicate does not list Magi 2. Higgsfield shows a Contact Sales button next to its price. "–" means not listed. [Magi 2 on ImagineArt](https://platform.imagine.art/models/sandai/magi-2.0?utm_source=github&utm_medium=repo&utm_campaign=magi-2-api&utm_content=price).

## Same prompt, 4 models

The same start frame and the same prompt, 5 seconds on each of four video models. Sound is on in every clip.

<p align="center"><img src="./assets/compare.gif" width="800" alt="One tea-pouring prompt and start frame run on Magi 2, Kling 4, Seedance 2.5 and MiniMax H3"></p>
<p align="center"><a href="./assets/clips/compare-grid.mp4">▶ Watch all 4 with sound</a> (each model's sound plays in turn)</p>

| Model | Repo | 5 s clip on ImagineArt | Watch |
|---|---|---|---|
| Magi 2 | [imagine-art/magi-2-api](https://github.com/imagine-art/magi-2-api) (this page) | being confirmed | [clip with sound](https://github.com/imagine-art/magi-2-api/blob/main/assets/clips/compare.mp4) |
| Kling 4 | [imagine-art/kling-4-api](https://github.com/imagine-art/kling-4-api) | $0.465 (720p) | [clip with sound](https://github.com/imagine-art/kling-4-api/blob/main/assets/clips/compare.mp4) |
| Seedance 2.5 | [imagine-art/seedance-2.5-api](https://github.com/imagine-art/seedance-2.5-api) | $0.975 (720p) | [clip with sound](https://github.com/imagine-art/seedance-2.5-api/blob/main/assets/clips/compare.mp4) |
| MiniMax H3 | [imagine-art/minimax-h3-api](https://github.com/imagine-art/minimax-h3-api) | $0.165 (768p) | [clip with sound](https://github.com/imagine-art/minimax-h3-api/blob/main/assets/clips/compare.mp4) |

```text
He pours the tea slowly, steam rising through the sunlight, he sets the kettle down, looks out the window and gives a small smile. Locked-off camera. Sound: kettle pour, cup clink, birds outside, quiet room.
```

<details><summary>Start frame prompt (seedream-v5.5, 16:9)</summary>

```text
Real 35mm film still, eye-level medium shot, 40mm lens. An old man in his late 70s with white stubble, thinning white hair and a lined face, wearing a grey wool cardigan over a plain collared shirt, sits at a small worn wooden kitchen table by a window in the early morning. He holds an old steel kettle with a clearly visible dent in its side, the spout just above an empty clear glass cup on the table, about to pour; nothing is pouring yet, the glass is completely empty and dry. A thin wisp of steam rises from the kettle spout. Very low, warm golden sunrise light comes through the window at a shallow angle, long warm shadows across the table, the steam glowing in the light, a small potted plant on the sill, a simple plain kitchen behind him slightly out of focus. Kodak Portra 400 grain, muted true-to-life colour, real skin texture with pores, age spots and fine wrinkles, real wool texture, real scratches on the steel. Correct hands with five fingers each. No text, no labels, no logos, no watermarks, no CGI sheen, no HDR.
```
</details>

## Contents

- [Magi 2 examples](#magi-2-examples)
- [Quickstart (60 seconds)](#quickstart-60-seconds)
- [Magi 2 parameters](#magi-2-parameters)
- [Magi 2 prompt tips](#magi-2-prompt-tips)
- [FAQ](#faq)
- [Related projects](#related-projects)

## Magi 2 examples

Real Magi 2 clips with the exact prompts that made them. Click a clip to watch with sound, copy the prompt, or run it on ImagineArt.

### Café table, morning to night · 20 s

<a href="./assets/clips/hero.mp4"><img src="./assets/hero.gif" width="640" alt="Magi 2 example: one café table by the window from morning to night in a single take, silent preview"></a>

Video prompt (`magi-2.0-frames`, 20 s, 1080p):

```text
One continuous locked-off take with no cuts, a day passing at a small corner cafe table by the window; the camera, table and chairs never move. Morning: soft sunlight, the woman in the cream sweater reads, closes her book, picks up her book and her coffee cup and carries both away as she walks out of frame to the left. Midday: hard sunlight, a couple walks in from the left, sits, laughs, then stands and walks out to the left. While the table stays empty the daylight slowly warms to golden evening over several seconds. Evening: a man walks in from the left carrying a plain brown paper notebook and a pen, sits, opens the notebook and writes by hand, then closes it and carries it out to the left. The street lamps outside slowly come on. Night: a waiter walks in from the left, wipes the table with a cloth and turns the chair up onto it. Every object and person stays solid and only moves when a hand moves it; nothing appears, vanishes or jumps. Real 35mm film look, correct hands, no text, no logos anywhere. Sound: cafe ambience that changes with the time of day, cups, chairs, a pen on paper, the street outside.
```

<details><summary>Start frame prompt (seedream-v5.5, 16:9)</summary>

```text
Real 35mm film still, locked-off eye-level medium-wide shot of a small corner cafe table by a large window in the early morning. A woman in her early 30s with shoulder-length brown hair, wearing a cream knit sweater, sits at the small round marble table reading a paperback book, a white ceramic cup of coffee beside her. Soft low morning sunlight comes through the window and falls across the table, a quiet city street with parked bicycles softly out of focus outside. Wooden chairs, a simple tiled floor. Kodak Portra 400 grain, muted true-to-life colour, real skin texture with pores, real knit texture. Correct hands with five fingers each. No text, no signs, no logos, no menu boards, no lettering on the window or the book cover, no watermarks, no CGI sheen, no HDR.
```
</details>

[Run this prompt on ImagineArt →](https://platform.imagine.art/models/sandai/magi-2.0?utm_source=github&utm_medium=repo&utm_campaign=magi-2-api&utm_content=example-hero)

### Tailor dialogue · 8 s

<a href="./assets/clips/dialogue.mp4"><img src="./assets/previews/dialogue.gif" width="640" alt="Magi 2 example: old tailor measures a jacket and speaks to camera, silent preview"></a>

Video prompt (`magi-2.0-frames`, 8 s, 1080p):

```text
An old tailor in a small wood-panelled shop measures a suit jacket on a mannequin, then turns his head, looks up at camera and says: "Measure twice. Cut once. Every time." Warm window light, natural lip-sync, calm low voice, real 35mm film look, correct hands, locked-off camera. Sound: his voice, the tape measure, faint street outside, no music.
```

<details><summary>Start frame prompt (seedream-v5.5, 16:9)</summary>

```text
Real 35mm film still, eye-level medium shot inside a small old wood-panelled tailor's shop. An old tailor in his early 70s with short grey hair, reading glasses pushed up on his forehead and a neat grey moustache, wearing a white shirt with rolled sleeves and a dark waistcoat, a yellow fabric tape measure around his neck, stands beside a mannequin wearing an unfinished navy suit jacket with white basting stitches, holding the tape across the shoulders. Warm window light from the left, bolts of wool fabric on wooden shelves behind him, a pair of heavy shears on the cutting table. Kodak Portra 400 grain, muted true-to-life colour, real skin texture with pores and age spots, real wool texture. Correct hands with five fingers each. No text, no numbers readable on the tape, no signs, no logos, no watermarks, no CGI sheen, no HDR.
```
</details>

[Run this prompt on ImagineArt →](https://platform.imagine.art/models/sandai/magi-2.0?utm_source=github&utm_medium=repo&utm_campaign=magi-2-api&utm_content=example-dialogue)

## Quickstart (60 seconds)

Get an API key at [platform.imagine.art](https://platform.imagine.art/?utm_source=github&utm_medium=repo&utm_campaign=magi-2-api&utm_content=quickstart), then:

```bash
export IMAGINE_API_KEY=your_key
```

`magi-2.0-frames` is image-to-video: make a start frame (any image model; here `imagineart-2.0`), then animate it.

### curl

```bash
curl -s https://api.imagine.art/v1/video/generate \
  -H "Authorization: Bearer $IMAGINE_API_KEY" -H "Content-Type: application/json" \
  -d '{"model": "magi-2.0-frames", "input": {"image_url": "https://…/start.jpg", "prompt": "the rider leans into the turn as the sun breaks through", "duration": "10"}}'
# -> {"status":"success","data":{"id":"…"}}. Poll GET /v1/generations/<id>/status until data.status is "completed"; the clip is data.videos[0].url
```

Full loop with the start frame and polling: [`examples/curl.sh`](./examples/curl.sh).

### Node.js with [@imagineartofficial/sdk](https://github.com/imagine-art/imagine-js)

```js
import { Imagine } from "@imagineartofficial/sdk"; // npm i @imagineartofficial/sdk

const imagine = new Imagine(); // reads IMAGINE_API_KEY

const frame = await imagine.image.generate({
  model: "imagineart-2.0",
  input: { prompt: "a red motorcycle on a wet coastal road at dawn", aspect_ratio: "16:9" },
});

const clip = await imagine.video.generate({
  model: "magi-2.0-frames",
  input: { image_url: frame.images?.[0]?.url, prompt: "the rider leans into the turn as the sun breaks through", duration: "10" },
});

console.log(clip.videos?.[0]?.url);
```

### Magi 2 API in Python

[`examples/python.py`](./examples/python.py) uses `requests` only: `pip install requests && python examples/python.py`.

### CLI and Claude Code (sign-in, no API key)

```bash
npx imagineart video "the rider leans into the turn as the sun breaks through" --model magi-2 --image ./start.jpg --duration 10

claude mcp add --transport http --scope user ImagineArt https://mcp.imagine.art   # then ask Claude for a Magi 2 video
```

## Magi 2 parameters

`POST https://api.imagine.art/v1/video/generate` with `{"model": "magi-2.0-frames", "input": {…}}`. Mode: image-to-video.

| Input | Type | Required | Range | Example |
|---|---|---|---|---|
| `image_url` | string (URL) | yes | public image URL, up to 2,048 characters | `"https://…/start.jpg"` |
| `prompt` | string | yes | 1 to 2,000 characters | `"One continuous locked-off take …"` |
| `duration` | string | no | "4" to "30" seconds | `"10"` |
| `end_image_url` | string (URL) | no | public image URL, up to 2,048 characters; the clip ends on it | `"https://…/end.jpg"` |
| `aspect_ratio` | string | no | "16:9", "9:16", "1:1", "4:3", "3:4" or "21:9" | `"9:16"` |
| `generate_audio` | boolean | no | `true` or `false` | `false` |

Output is 1080p MP4 with an AAC stereo track. There is no resolution input. Live list: `GET https://api.imagine.art/v1/models/magi-2.0-frames`.

### Text-to-video (`magi-2.0`)

Same endpoint, with `{"model": "magi-2.0", "input": {…}}` and no start image.

| Input | Type | Required | Range | Example |
|---|---|---|---|---|
| `prompt` | string | yes | 1 to 2,000 characters | `"a lighthouse in a storm"` |
| `duration` | string | no | "4" to "30" seconds | `"10"` |
| `aspect_ratio` | string | no | "16:9", "9:16", "1:1", "4:3", "3:4" or "21:9" | `"9:16"` |
| `generate_audio` | boolean | no | `true` or `false` | `false` |

Live list: `GET https://api.imagine.art/v1/models/magi-2.0`.

Output URLs are signed and expire after 166 hours, so download the clips you want to keep.

`python scripts/check_repo.py --live` compares the two tables above with the live model list; CI runs it weekly.

## Magi 2 prompt tips

Formula: Start image: subject + place + light. Video prompt: action + camera move + `Sound:` what you hear.

- For one long shot, say `one continuous take` and walk through it in order (`Morning: … Midday: … Night: …`).
- Describe the sound in the same prompt (`Sound: engine roar, wind. No music.`). The clip comes back with it.
- Put the subject and the light in the start image; spend the video prompt on camera movement and what changes.
- For spoken lines, quote them exactly and say who says them.

Made a good Magi 2 clip? [Share the prompt](https://github.com/imagine-art/magi-2-api/issues/new?template=share-a-prompt.yml) and it may be added to the examples with credit.

## FAQ

**What is the Magi 2 API price?** It is being confirmed and will be added here. Current price: [Magi 2 on ImagineArt](https://platform.imagine.art/models/sandai/magi-2.0?utm_source=github&utm_medium=repo&utm_campaign=magi-2-api&utm_content=faq-price).

**Is there a free tier?** Plans and any free credits are listed on [platform.imagine.art](https://platform.imagine.art/?utm_source=github&utm_medium=repo&utm_campaign=magi-2-api&utm_content=faq-free).

**How do I call the Magi 2 API from Python?** POST JSON to `/v1/video/generate` and poll `/v1/generations/<id>/status`. [`examples/python.py`](./examples/python.py) does it in about 40 lines with `requests`.

**How long can a Magi 2 clip be?** 30 seconds (`duration` "4" to "30").

**Does it generate audio?** Yes. Every example clip came back with an AAC stereo track. Describe the sound in the prompt; send `"generate_audio": false` to turn audio off.

**Can I use the videos commercially?** See ImagineArt's terms on [platform.imagine.art](https://platform.imagine.art/?utm_source=github&utm_medium=repo&utm_campaign=magi-2-api&utm_content=faq-terms).

**Magi 2 vs Kling 4: which should I use?** Magi 2: 4 to 30 s, 1080p only, single takes. Kling 4: 3 to 30 s, 720p or 1080p. Both made the same tea clip [above](#same-prompt-4-models); see [Kling 4 API](https://github.com/imagine-art/kling-4-api) for its examples.

**Is text-to-video available?** Yes: send a `prompt` and no `image_url` to `magi-2.0`. To animate an image, use `magi-2.0-frames`, as in the quickstart.

## Related projects

- [Kling 4 API](https://github.com/imagine-art/kling-4-api): up to 30 s of motion with sound, 720p or 1080p.
- [Seedance 2.5 API](https://github.com/imagine-art/seedance-2.5-api): multi-shot scenes with sound in one call.
- [MiniMax H3 API](https://github.com/imagine-art/minimax-h3-api): video with stereo sound from one image.
- [ImagineArt JavaScript SDK](https://github.com/imagine-art/imagine-js): `@imagineartofficial/sdk`, typed client with polling and retries.
- [ImagineArt CLI](https://github.com/imagine-art/cli): generate from your terminal and connect the ImagineArt MCP server with `npx imagineart`.
- [ImagineArt Skills](https://github.com/imagine-art/skills): skills for Claude Code, Codex and Cursor that make images, video, music and voice.

If this page saved you time, a ⭐ helps other developers find it. Code is [MIT](./LICENSE); the example clips and frames were made with ImagineArt.
