<sub>Last updated 2026-12-12</sub>

# Magi 2 API (MAGI-2 API, Magi 2.0, Sand AI Magi-2)

**TL;DR:** Magi 2 is Sand AI's video model for long single takes. Through the ImagineArt API it animates one start image into a 4 to 30 second 1080p clip, with sound. ImagineArt's Magi 2 price is being confirmed.

[![GitHub stars](https://img.shields.io/github/stars/imagine-art/magi-2-api?style=flat&label=stars)](https://github.com/imagine-art/magi-2-api) [![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](./LICENSE) [![Powered by ImagineArt](https://img.shields.io/badge/Powered_by-ImagineArt-111111)](https://platform.imagine.art/models/sandai/magi-2.0?utm_source=github&utm_medium=repo&utm_campaign=magi-2-api&utm_content=badge)

<p align="center"><img src="./assets/hero.gif" width="800" alt="Magi 2 API example clip: Single continuous take"></p>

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

### Cinematic · 10 s

<a href="./assets/clips/hero.mp4"><img src="./assets/hero.gif" width="640" alt="Magi 2 hero example clip, silent preview"></a>

Video prompt (`magi-2.0`, 10 s, 1080p):

```text
Single continuous take. 0-3s: low tracking shot racing beside a vintage red motorcycle on a wet coastal cliff road at dawn, spray kicking off the tires. 3-7s: the camera rises over the rider as the road bends and the sea opens up below, waves exploding against the rocks. 7-10s: the rider leans into the turn as the sun breaks through the clouds. Sound: engine roar rising and falling, rushing wind, distant surf. No music.
```

<details><summary>Start frame prompt (imagineart-2.0, 16:9)</summary>

```text
Low side-angle chase shot of one rider on a vintage red motorcycle speeding along a wet coastal cliff road at dawn, the whole bike in frame, spray kicking off the tires, the sea and rocks far below on the right, soft dawn light through clouds, motion blur on the road, cinematic photo
```
</details>

[Run this prompt on ImagineArt →](https://platform.imagine.art/models/sandai/magi-2.0?utm_source=github&utm_medium=repo&utm_campaign=magi-2-api&utm_content=example-hero)

### Dialogue · 8 s

<a href="./assets/clips/dialogue.mp4"><img src="./assets/previews/dialogue.gif" width="640" alt="Magi 2 dialogue example clip, silent preview"></a>

Video prompt (`magi-2.0`, 8 s, 1080p):

```text
A street food vendor in a busy night market tosses noodles in a flaming wok, then looks at the camera and says: "Thirty years. Same pan. Same recipe." Handheld medium close-up, neon signs blurred behind him. Sound: sizzling oil, crowd chatter, a scooter passing.
```

<details><summary>Start frame prompt (imagineart-2.0, 16:9)</summary>

```text
Handheld medium close-up of a middle-aged street food vendor at a busy night market tossing noodles in a flaming wok, neon signs blurred behind him, steam and fire, cinematic photo
```
</details>

[Run this prompt on ImagineArt →](https://platform.imagine.art/models/sandai/magi-2.0?utm_source=github&utm_medium=repo&utm_campaign=magi-2-api&utm_content=example-dialogue)

### Single take · 12 s

<a href="./assets/clips/timed.mp4"><img src="./assets/previews/timed.gif" width="640" alt="Magi 2 timed example clip, silent preview"></a>

Video prompt (`magi-2.0`, 12 s, 1080p):

```text
0-4s: wide shot of a lighthouse on black rocks in a storm, waves crashing over it. 4-8s: inside, an old keeper lights the lamp, warm glow on his face. 8-12s: close-up of the giant lens turning as the beam sweeps out over the dark sea. Sound: howling wind, thunder, the creak of the lamp mechanism.
```

<details><summary>Start frame prompt (imagineart-2.0, 16:9)</summary>

```text
Wide shot of a lighthouse on black rocks in a violent storm at night, huge waves crashing over the rocks, dark clouds, cinematic photo
```
</details>

[Run this prompt on ImagineArt →](https://platform.imagine.art/models/sandai/magi-2.0?utm_source=github&utm_medium=repo&utm_campaign=magi-2-api&utm_content=example-timed)

### Product ad · 6 s

<a href="./assets/clips/product.mp4"><img src="./assets/previews/product.gif" width="640" alt="Magi 2 product example clip, silent preview"></a>

Video prompt (`magi-2.0`, 6 s, 1080p):

```text
A matte black wristwatch rotates slowly on a slab of wet black stone as droplets fall in slow motion around it. Slow orbit camera, studio rim light, reflections on the stone. Sound: soft drips, a low hum, one clean tick at the end.
```

<details><summary>Start frame prompt (imagineart-2.0, 16:9)</summary>

```text
A matte black wristwatch with no logo or text resting on a slab of wet black stone, water droplets frozen in the air around it, studio rim light, reflections on the stone, dark background, product photo
```
</details>

[Run this prompt on ImagineArt →](https://platform.imagine.art/models/sandai/magi-2.0?utm_source=github&utm_medium=repo&utm_campaign=magi-2-api&utm_content=example-product)

## Quickstart (60 seconds)

Get an API key at [platform.imagine.art](https://platform.imagine.art/?utm_source=github&utm_medium=repo&utm_campaign=magi-2-api&utm_content=quickstart), then:

```bash
export IMAGINE_API_KEY=your_key
```

Magi 2 on the API is image-to-video: make a start frame (any image model; here `imagineart-2.0`), then animate it.

### curl

```bash
curl -s https://api.imagine.art/v1/video/generate \
  -H "Authorization: Bearer $IMAGINE_API_KEY" -H "Content-Type: application/json" \
  -d '{"model": "magi-2.0", "input": {"image_url": "https://…/start.jpg", "prompt": "the rider leans into the turn as the sun breaks through", "duration": "10"}}'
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
  model: "magi-2.0",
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

`POST https://api.imagine.art/v1/video/generate` with `{"model": "magi-2.0", "input": {…}}`. Mode: image-to-video.

| Input | Type | Required | Range | Example |
|---|---|---|---|---|
| `image_url` | string (URL) | yes | public image URL, up to 2,048 characters | `"https://…/start.jpg"` |
| `prompt` | string | yes | 1 to 2,000 characters | `"Single continuous take. …"` |
| `duration` | string | no | "4" to "30" seconds | `"10"` |

Output is 1080p MP4 with an AAC stereo track. There is no resolution input. Live list: `GET https://api.imagine.art/v1/models/magi-2.0`.

## Magi 2 prompt tips

Formula: Start image: subject + place + light. Video prompt: action + camera move + `Sound:` what you hear.

- For one long shot, say `Single continuous take` and add time marks (`0-3s: … 3-7s: …`), as in the hero example.
- Describe the sound in the same prompt (`Sound: engine roar, wind. No music.`). The clip comes back with it.
- Put the subject and the light in the start image; spend the video prompt on camera movement and what changes.
- For spoken lines, quote them exactly and say who says them.

Made a good Magi 2 clip? [Share the prompt](https://github.com/imagine-art/magi-2-api/issues/new?template=share-a-prompt.yml) and it may be added to the examples with credit.

## FAQ

**What is the Magi 2 API price?** It is being confirmed and will be added here. Current price: [Magi 2 on ImagineArt](https://platform.imagine.art/models/sandai/magi-2.0?utm_source=github&utm_medium=repo&utm_campaign=magi-2-api&utm_content=faq-price).

**Is there a free tier?** Plans and any free credits are listed on [platform.imagine.art](https://platform.imagine.art/?utm_source=github&utm_medium=repo&utm_campaign=magi-2-api&utm_content=faq-free).

**How do I call the Magi 2 API from Python?** POST JSON to `/v1/video/generate` and poll `/v1/generations/<id>/status`. [`examples/python.py`](./examples/python.py) does it in about 40 lines with `requests`.

**How long can a Magi 2 clip be?** 30 seconds (`duration` "4" to "30").

**Does it generate audio?** Yes. Every example clip came back with an AAC stereo track. Describe the sound in the prompt; there is no input to turn audio off.

**Can I use the videos commercially?** See ImagineArt's terms on [platform.imagine.art](https://platform.imagine.art/?utm_source=github&utm_medium=repo&utm_campaign=magi-2-api&utm_content=faq-terms).

**Magi 2 vs Kling 4: which should I use?** Magi 2: 4 to 30 s, 1080p only, single takes. Kling 4: 3 to 30 s, 720p or 1080p. Both made the same tea clip [above](#same-prompt-4-models); see [Kling 4 API](https://github.com/imagine-art/kling-4-api) for its examples.

**Is text-to-video available?** Not through the API: `image_url` is required. Make the start frame with any image model, as in the quickstart.

## Related projects

- [Kling 4 API](https://github.com/imagine-art/kling-4-api): up to 30 s of motion with sound, 720p or 1080p.
- [Seedance 2.5 API](https://github.com/imagine-art/seedance-2.5-api): multi-shot scenes with sound in one call.
- [MiniMax H3 API](https://github.com/imagine-art/minimax-h3-api): video with stereo sound from one image.
- [ImagineArt JavaScript SDK](https://github.com/imagine-art/imagine-js): `@imagineartofficial/sdk`, typed client with polling and retries.
- [ImagineArt CLI](https://github.com/imagine-art/cli): generate from your terminal and connect the ImagineArt MCP server with `npx imagineart`.
- [ImagineArt Skills](https://github.com/imagine-art/skills): skills for Claude Code, Codex and Cursor that make images, video, music and voice.

If this page saved you time, a ⭐ helps other developers find it. Code is [MIT](./LICENSE); the example clips and frames were made with ImagineArt.
