function saveBlob(blob, filename) {
  const url = URL.createObjectURL(blob);
  const link = Object.assign(document.createElement("a"), {
    href: url,
    download: filename,
  });
  document.body.append(link);
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

function imageFromSvg(svg) {
  return new Promise((resolve, reject) => {
    const url = URL.createObjectURL(new Blob([svg], {type: "image/svg+xml"}));
    const image = new Image();
    image.onload = () => {
      URL.revokeObjectURL(url);
      resolve(image);
    };
    image.onerror = () => {
      URL.revokeObjectURL(url);
      reject(new Error("The SVG could not be converted to an image"));
    };
    image.src = url;
  });
}

export function downloadSvg(svg) {
  saveBlob(new Blob([svg], {type: "image/svg+xml"}), "avatar.svg");
}

export async function downloadPng(svg) {
  const svgDocument = new DOMParser().parseFromString(svg, "image/svg+xml");
  const svgElement = svgDocument.documentElement;
  const viewBox = (svgElement.getAttribute("viewBox") || "0 0 528 528")
    .trim()
    .split(/\s+/)
    .map(Number);
  const sourceWidth = viewBox[2] || 528;
  const sourceHeight = viewBox[3] || 528;
  const scale = 1024 / Math.max(sourceWidth, sourceHeight);
  const canvas = document.createElement("canvas");
  canvas.width = Math.round(sourceWidth * scale);
  canvas.height = Math.round(sourceHeight * scale);
  const image = await imageFromSvg(svg);
  canvas.getContext("2d").drawImage(image, 0, 0, canvas.width, canvas.height);

  const png = await new Promise((resolve) => canvas.toBlob(resolve, "image/png"));
  if (!png) {
    throw new Error("The browser could not create the PNG");
  }
  saveBlob(png, "avatar.png");
}
