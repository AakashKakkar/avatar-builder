const ENDPOINT = "/api/avatar";

export async function fetchCatalog() {
  const response = await fetch(ENDPOINT);
  if (!response.ok) {
    throw new Error("The avatar catalog could not be loaded");
  }
  return response.json();
}

export async function renderAvatar(payload) {
  const response = await fetch(ENDPOINT, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify(payload),
  });

  if (!response.ok) {
    const result = await response.json().catch(() => ({}));
    throw new Error(result.error || "The avatar could not be rendered");
  }

  return response.text();
}
