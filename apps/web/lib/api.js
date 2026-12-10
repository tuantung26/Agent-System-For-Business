const root = (process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000") + "/api/v1";

async function request(path, {token, body, method} = {}) {
  const headers = {};
  if (token) headers.Authorization = "Bearer " + token;
  if (body) headers["Content-Type"] = "application/json";
  const response = await fetch(root + path, {
    method: method ?? (body ? "POST" : "GET"), headers,
    body: body ? JSON.stringify(body) : undefined,
  });
  if (!response.ok) {
    const error = await response.json().catch(() => ({}));
    throw new Error(typeof error.detail === "string" ? error.detail : "Yêu cầu thất bại (" + response.status + ").");
  }
  return response;
}

export async function api(path, options) {
  const response = await request(path, options);
  if (response.status !== 204) return response.json();
}

export async function stream(path, options, onEvent) {
  const response = await request(path, options);
  const reader = response.body.pipeThrough(new TextDecoderStream()).getReader();
  let buffer = "";
  try {
    while (true) {
      const {value, done} = await reader.read();
      if (done) break;
      buffer += value;
      let end = buffer.indexOf("\n\n");
      while (end !== -1) {
        const [eventLine, dataLine] = buffer.slice(0, end).split("\n");
        onEvent(eventLine.slice(7), JSON.parse(dataLine.slice(6)));
        buffer = buffer.slice(end + 2);
        end = buffer.indexOf("\n\n");
      }
    }
  } finally {
    await reader.cancel();
  }
}
