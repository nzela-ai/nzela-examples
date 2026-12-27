import base64
import os
import httpx

resp = httpx.post(
    "https://api.nzela.dev/v1/chat/completions",
    headers={
        "Authorization": f"Bearer {os.environ['NZELA_API_KEY']}",
        "Content-Type": "application/json",
    },
    json={
        "model": "google/gemini-nano-banana-3",
        "messages": [
            {"role": "user", "content": "Minimalist dark architectural horizon wave, studio lighting"}
        ],
        "modalities": ["image", "text"],
        "image_config": {"aspect_ratio": "16:9"},
    },
    timeout=90.0,
)
resp.raise_for_status()
images = resp.json()["choices"][0]["message"].get("images", [])
for i, img in enumerate(images):
    _, b64 = img["image_url"]["url"].split(",", 1)
    with open(f"output_{i}.png", "wb") as f:
        f.write(base64.b64decode(b64))
    print(f"Saved output_{i}.png")
