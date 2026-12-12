// Magi 2 through the ImagineArt API with @imagineartofficial/sdk.
// npm i @imagineartofficial/sdk, set IMAGINE_API_KEY, then: node examples/node.mjs
import { Imagine } from "@imagineartofficial/sdk";

const FRAME_PROMPT = "Real 35mm film still, eye-level medium shot inside a small old wood-panelled tailor's shop. An old tailor in his early 70s with short grey hair, reading glasses pushed up on his forehead and a neat grey moustache, wearing a white shirt with rolled sleeves and a dark waistcoat, a yellow fabric tape measure around his neck, stands beside a mannequin wearing an unfinished navy suit jacket with white basting stitches, holding the tape across the shoulders. Warm window light from the left, bolts of wool fabric on wooden shelves behind him, a pair of heavy shears on the cutting table. Kodak Portra 400 grain, muted true-to-life colour, real skin texture with pores and age spots, real wool texture. Correct hands with five fingers each. No text, no numbers readable on the tape, no signs, no logos, no watermarks, no CGI sheen, no HDR.";
const VIDEO_PROMPT = "An old tailor in a small wood-panelled shop measures a suit jacket on a mannequin, then turns his head, looks up at camera and says: 'Measure twice. Cut once. Every time.' Warm window light, natural lip-sync, calm low voice, real 35mm film look, correct hands, locked-off camera. Sound: his voice, the tape measure, faint street outside, no music.";

const imagine = new Imagine(); // reads IMAGINE_API_KEY

const frame = await imagine.image.generate({
  model: "imagineart-2.0",
  input: { prompt: FRAME_PROMPT, aspect_ratio: "16:9" },
});
console.log("start frame:", frame.images?.[0]?.url);

const clip = await imagine.video.generate(
  { model: "magi-2.0", input: { image_url: frame.images?.[0]?.url, prompt: VIDEO_PROMPT, duration: "8" } },
  { timeoutMs: 15 * 60_000 },
);
console.log("video:", clip.videos?.[0]?.url);
