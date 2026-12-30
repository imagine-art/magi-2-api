// Magi 2 through the ImagineArt API with @imagineartofficial/sdk.
// npm i @imagineartofficial/sdk, set IMAGINE_API_KEY, then: node examples/node.mjs
// With no options it makes the café example. Use --help to animate your own image or prompt.
import { existsSync } from "node:fs";
import { writeFile } from "node:fs/promises";
import { dirname } from "node:path";
import { parseArgs } from "node:util";
import { Imagine } from "@imagineartofficial/sdk";

const FRAME_PROMPT = "Real 35mm film still, locked-off eye-level medium-wide shot of a small corner cafe table by a large window in the early morning. A woman in her early 30s with shoulder-length brown hair, wearing a cream knit sweater, sits at the small round marble table reading a paperback book, a white ceramic cup of coffee beside her. Soft low morning sunlight comes through the window and falls across the table, a quiet city street with parked bicycles softly out of focus outside. Wooden chairs, a simple tiled floor. Kodak Portra 400 grain, muted true-to-life colour, real skin texture with pores, real knit texture. Correct hands with five fingers each. No text, no signs, no logos, no menu boards, no lettering on the window or the book cover, no watermarks, no CGI sheen, no HDR.";
const VIDEO_PROMPT = "One continuous locked-off take with no cuts, a day passing at a small corner cafe table by the window; the camera, table and chairs never move. Morning: soft sunlight, the woman in the cream sweater reads, closes her book, picks up her book and her coffee cup and carries both away as she walks out of frame to the left. Midday: hard sunlight, a couple walks in from the left, sits, laughs, then stands and walks out to the left. While the table stays empty the daylight slowly warms to golden evening over several seconds. Evening: a man walks in from the left carrying a plain brown paper notebook and a pen, sits, opens the notebook and writes by hand, then closes it and carries it out to the left. The street lamps outside slowly come on. Night: a waiter walks in from the left, wipes the table with a cloth and turns the chair up onto it. Every object and person stays solid and only moves when a hand moves it; nothing appears, vanishes or jumps. Real 35mm film look, correct hands, no text, no logos anywhere. Sound: cafe ambience that changes with the time of day, cups, chairs, a pen on paper, the street outside.";

const ASPECT_RATIOS = ["16:9", "9:16", "1:1", "4:3", "3:4", "21:9"];
const USAGE = `Usage: node examples/node.mjs [options]
  --prompt TEXT         video prompt, up to 2,000 characters
  --image URL           animate your own start image (no start frame is generated)
  --frame-prompt TEXT   prompt for a new start frame
  --text-to-video       no start image (model magi-2.0)
  --end-image URL       image the clip should end on
  --duration SECONDS    4 to 30 (default: 20)
  --aspect-ratio RATIO  ${ASPECT_RATIOS.join(", ")}
  --no-audio            make a silent clip
  --resume ID           wait for a video job you already submitted
  --download FILE       save the clip to this new file`;

function fail(message) {
  console.error(message);
  process.exit(2);
}

// Every input is checked before the first request, so a bad value never costs a paid start frame.
function readArgs() {
  const text = { type: "string" };
  const flag = { type: "boolean" };
  let args;
  try {
    ({ values: args } = parseArgs({
      options: {
        prompt: text, image: text, "frame-prompt": text, "text-to-video": flag, "end-image": text,
        duration: text, "aspect-ratio": text, "no-audio": flag, resume: text, download: text, help: flag,
      },
    }));
  } catch (error) {
    fail(error.message);
  }
  if (args.help) {
    console.log(USAGE);
    process.exit(0);
  }
  if (args.download !== undefined && existsSync(args.download)) fail(`${args.download} already exists`);
  if (args.download !== undefined && !existsSync(dirname(args.download))) fail(`there is no folder to save ${args.download} in`);
  if (args.resume !== undefined) {
    if (Object.keys(args).some((k) => k !== "resume" && k !== "download")) fail("--resume only combines with --download");
    return args;
  }
  args.duration ??= "20";
  if (!/^([4-9]|[12][0-9]|30)$/.test(args.duration)) fail("--duration must be from 4 to 30");
  if (args["aspect-ratio"] !== undefined && !ASPECT_RATIOS.includes(args["aspect-ratio"])) {
    fail(`--aspect-ratio must be one of ${ASPECT_RATIOS.join(", ")}`);
  }
  for (const name of ["prompt", "frame-prompt"]) {
    const value = args[name];
    if (value !== undefined && (value === "" || [...value].length > 2000)) fail(`--${name} must be 1 to 2,000 characters`);
  }
  for (const name of ["image", "end-image"]) {
    const value = args[name];
    if (value !== undefined && !(/^https?:\/\//.test(value) && value.length <= 2048)) {
      fail(`--${name} must be an http(s) URL of up to 2,048 characters`);
    }
  }
  const starts = ["image", "frame-prompt", "text-to-video"].filter((name) => args[name] !== undefined).length;
  if (starts > 1) fail("use only one of --image, --frame-prompt and --text-to-video");
  if (args["text-to-video"] && args["end-image"] !== undefined) {
    fail("--end-image needs a start image, so it cannot be used with --text-to-video");
  }
  if ((starts > 0) !== (args.prompt !== undefined)) fail("--prompt goes together with --image, --frame-prompt or --text-to-video");
  return args;
}

const args = readArgs();
const imagine = new Imagine(); // reads IMAGINE_API_KEY

// Submit and wait separately, so the id is on screen before the long wait: if polling gives up,
// the job may still finish, and you can fetch it with imagine.generations.get(id).
async function generate(kind, params, options) {
  const { id } = await imagine[kind].generate(params, { wait: false });
  console.error(`${kind} generation id: ${id}`);
  return imagine.generations.wait(id, options);
}

const VIDEO_WAIT = { pollIntervalMs: 5000, timeoutMs: 15 * 60_000 };

async function makeClip() {
  const input = { prompt: args.prompt ?? VIDEO_PROMPT, duration: args.duration };
  if (args["aspect-ratio"]) input.aspect_ratio = args["aspect-ratio"];
  if (args["no-audio"]) input.generate_audio = false;
  let model = "magi-2.0";
  if (!args["text-to-video"]) {
    model = "magi-2.0-frames";
    if (args["end-image"]) input.end_image_url = args["end-image"];
    input.image_url = args.image;
    if (!input.image_url) {
      const frame = await generate("image", {
        model: "imagineart-2.0",
        input: { prompt: args["frame-prompt"] ?? FRAME_PROMPT, aspect_ratio: args["aspect-ratio"] ?? "16:9" },
      }, { pollIntervalMs: 3000 });
      input.image_url = frame.images?.[0]?.url;
      console.log("start frame:", input.image_url);
    }
  }
  return generate("video", { model, input }, VIDEO_WAIT);
}

const clip = args.resume ? await imagine.generations.wait(args.resume, VIDEO_WAIT) : await makeClip();
const url = clip.videos?.[0]?.url;
if (!url) {
  console.error("that job has no video: --resume needs a video generation id");
  process.exit(1);
}
console.log("video:", url);
if (args.download) {
  // The signed URL needs no key, so none is sent to the file host.
  const response = await fetch(url);
  if (!response.ok) throw new Error(`download failed: HTTP ${response.status}`);
  await writeFile(args.download, Buffer.from(await response.arrayBuffer()), { flag: "wx" });
  console.log("saved:", args.download);
}
