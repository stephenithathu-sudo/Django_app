import os
import requests
from pathlib import Path
from dotenv import load_dotenv

# Load .env from the script directory if present
env_path = Path(__file__).parent / ".env"
load_dotenv(env_path)

def ask_kimi(prompt, stream=False, max_tokens=2048, temperature=0.7):
    api_key = os.environ.get("NVIDIA_API_KEY")
    if not api_key:
        raise EnvironmentError(
            "NVIDIA_API_KEY not set. Add a .env file with `NVIDIA_API_KEY=...` "
            "in the same folder as KIMI.py or set the environment variable."
        )

    url = "https://integrate.api.nvidia.com/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Accept": "text/event-stream" if stream else "application/json"
    }
    payload = {
        "model": "moonshotai/kimi-k2.6",
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 2048,
        "temperature": 0.7,
        "top_p": 1.0,
        "stream": stream,
    }

    response = requests.post(url, headers=headers, json=payload, stream=stream)
    response.raise_for_status()  # raises an error on bad status codes

    if stream:
        full_text = ""
        for line in response.iter_lines():
            if line:
                decoded = line.decode("utf-8")
                if decoded.startswith("data: ") and decoded != "data: [DONE]":
                    import json
                    chunk = json.loads(decoded[6:])
                    delta = chunk["choices"][0]["delta"].get("content", "")
                    print(delta, end="", flush=True)
                    full_text += delta
        print()
        return full_text
    else:
        data = response.json()
        return data["choices"][0]["message"]["content"]


if __name__ == "__main__":
    reply = ask_kimi("here is my github repository can review it and tell me change to make https://github.com/stephenithathu-sudo/MyPythonProjects")
    print(reply)