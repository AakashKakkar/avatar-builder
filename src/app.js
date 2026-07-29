import {fetchCatalog, renderAvatar} from "./api.js";
import {AvatarPreview} from "./components/avatar-preview.js";
import {PartControls} from "./components/part-controls.js";
import {downloadPng, downloadSvg} from "./downloads.js";

const form = document.querySelector("#avatar-form");
const preview = new AvatarPreview(
  document.querySelector("#avatar-preview"),
  document.querySelector("#render-state"),
);
const svgButton = document.querySelector("#download-svg");
const pngButton = document.querySelector("#download-png");
const copyState = document.querySelector("#copy-state");

let controls;
let currentSvg = "";
let renderTimer;
let renderSequence = 0;

function compactCount(value) {
  const count = BigInt(value);
  const scales = [
    [10n ** 27n, "octillion"],
    [10n ** 24n, "septillion"],
    [10n ** 21n, "sextillion"],
    [10n ** 18n, "quintillion"],
    [10n ** 15n, "quadrillion"],
    [10n ** 12n, "trillion"],
  ];
  const match = scales.find(([scale]) => count >= scale);
  if (!match) return count.toLocaleString();

  const [scale, label] = match;
  const tenths = (count * 10n) / scale;
  const fraction = tenths % 10n;
  return `${tenths / 10n}${fraction ? `.${fraction}` : ""} ${label}+`;
}

function setExportsEnabled(enabled) {
  svgButton.disabled = !enabled;
  pngButton.disabled = !enabled;
}

async function updateAvatar() {
  const sequence = ++renderSequence;
  preview.loading();
  setExportsEnabled(false);
  try {
    const svg = await renderAvatar(controls.value());
    if (sequence !== renderSequence) return;
    currentSvg = svg;
    preview.show(svg);
    setExportsEnabled(true);
  } catch (error) {
    if (sequence !== renderSequence) return;
    preview.error(error.message);
  }
}

function scheduleUpdate() {
  clearTimeout(renderTimer);
  renderTimer = setTimeout(updateAvatar, 120);
}

document.querySelector("#reset").addEventListener("click", () => {
  controls.reset();
  updateAvatar();
});

document.querySelector("#randomize").addEventListener("click", () => {
  controls.randomize();
  updateAvatar();
});

svgButton.addEventListener("click", () => downloadSvg(currentSvg));
pngButton.addEventListener("click", async () => {
  pngButton.disabled = true;
  try {
    await downloadPng(currentSvg);
  } catch (error) {
    preview.error(error.message);
  } finally {
    pngButton.disabled = false;
  }
});

document.querySelector("#copy-json").addEventListener("click", async () => {
  await navigator.clipboard.writeText(JSON.stringify(controls.value(), null, 2));
  copyState.textContent = "Copied";
  setTimeout(() => {
    copyState.textContent = "";
  }, 1800);
});

async function start() {
  try {
    const catalog = await fetchCatalog();
    controls = new PartControls(form, catalog.options, catalog.defaults, scheduleUpdate);
    controls.initialize();
    document.querySelector("#part-count").textContent = Object.values(catalog.counts)
      .reduce((total, count) => total + count, 0)
      .toLocaleString();
    document.querySelector("#combination-count").textContent =
      compactCount(catalog.component_combinations);
    await updateAvatar();
  } catch (error) {
    preview.error(error.message);
  }
}

start();
