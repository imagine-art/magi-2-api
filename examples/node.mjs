// Magi 2 through the ImagineArt API with @imagineartofficial/sdk.
// npm i @imagineartofficial/sdk, set IMAGINE_API_KEY, then: node examples/node.mjs
import { Imagine } from "@imagineartofficial/sdk";

const FRAME_PROMPT = "Low side-angle chase shot of one rider on a vintage red motorcycle speeding along a wet coastal cliff road at dawn, the whole bike in frame, spray kicking off the tires, the sea and rocks far below on the right, soft dawn light through clouds, motion blur on the road, cinematic photo";
const VIDEO_PROMPT = "Single continuous take. 0-3s: low tracking shot racing beside a vintage red motorcycle on a wet coastal cliff road at dawn, spray kicking off the tires. 3-7s: the camera rises over the rider as the road bends and the sea opens up below, waves exploding against the rocks. 7-10s: the rider leans into the turn as the sun breaks through the clouds. Sound: engine roar rising and falling, rushing wind, distant surf. No music.";

const imagine = new Imagine(); // reads IMAGINE_API_KEY

const frame = await imagine.image.generate({
  model: "imagineart-2.0",
  input: { prompt: FRAME_PROMPT, aspect_ratio: "16:9" },
});
console.log("start frame:", frame.images?.[0]?.url);

const clip = await imagine.video.generate(
  { model: "magi-2.0", input: { image_url: frame.images?.[0]?.url, prompt: VIDEO_PROMPT, duration: "10" } },
  { timeoutMs: 15 * 60_000 },
);
console.log("video:", clip.videos?.[0]?.url);
