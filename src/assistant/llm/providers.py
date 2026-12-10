import os

import httpx


class OpenAICompatible:
    def __init__(self, url, model, timeout):
        self.url = url.rstrip("/") + "/chat/completions"
        self.model = model
        self.timeout = timeout

    async def choose(self, prompt, message):
        headers = {}
        api_key = os.environ.get("ASSISTANT_LLM_KEY")
        if api_key:
            headers["Authorization"] = f"Bearer {api_key}"
        async with httpx.AsyncClient(timeout=self.timeout, headers=headers) as client:
            response = await client.post(self.url, json={
                "model": self.model,
                "response_format": {"type": "json_object"},
                "messages": [
                    {"role": "system", "content": prompt},
                    {"role": "user", "content": message},
                ],
            })
            response.raise_for_status()
            return response.json()["choices"][0]["message"]["content"]
