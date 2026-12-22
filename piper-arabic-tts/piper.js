import * as tts from "https://cdn.jsdelivr.net/npm/@mintplex-labs/piper-tts-web/+esm";

const $ = (id) => document.getElementById(id);

const loadBtn = $("load");
const speakBtn = $("speak");
const stopBtn = $("stop");
const statusEl = $("status");
const textEl = $("text");
const player = $("player");
const rateEl = $("rate");
const ratev = $("ratev");

let audioUrl = null;
let abortController = null;

const VOICE_ID = "ar_JO-kareem-medium";

function setStatus(msg) {
  statusEl.textContent = msg;
}

rateEl.addEventListener("input", () => {
  ratev.textContent = Number(rateEl.value).toFixed(2);
});

loadBtn.addEventListener("click", async () => {
  try {
    setStatus("Downloading voice model...");
    loadBtn.disabled = true;

    await tts.download(VOICE_ID);
    setStatus("Voice loaded ✓");
    speakBtn.disabled = false;
    stopBtn.disabled = false;
  } catch (e) {
    console.error(e);
    setStatus("Load failed");
    loadBtn.disabled = false;
  }
});

speakBtn.addEventListener("click", async () => {
  const text = textEl.value.trim();
  if (!text) return;

  try {
    setStatus("Generating...");
    if (abortController) abortController.abort();
    abortController = new AbortController();

    const wav = await tts.predict({ text, voiceId: VOICE_ID });

    if (audioUrl) URL.revokeObjectURL(audioUrl);
    audioUrl = URL.createObjectURL(wav);

    player.src = audioUrl;
    player.playbackRate = Number(rateEl.value);
    await player.play();

    setStatus("Ready");
  } catch (e) {
    console.error(e);
    setStatus("Generation failed");
  }
});

stopBtn.addEventListener("click", () => {
  if (abortController) abortController.abort();
  player.pause();
  player.currentTime = 0;
  setStatus("Stopped");
});
