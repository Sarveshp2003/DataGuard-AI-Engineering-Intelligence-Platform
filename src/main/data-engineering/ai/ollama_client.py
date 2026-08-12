import json
import os
import urllib.request


OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
OLLAMA_URL = f"{OLLAMA_HOST}/api/generate"
MODEL = "qwen2.5:7b"


def ask_ollama(prompt: str) -> str:
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
    }

    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            result = json.loads(response.read().decode("utf-8"))
        return result.get("response", "")
    except Exception as exc:
        # Ollama not available — return a safe placeholder so pipeline can continue
        return f"OLLAMA_UNAVAILABLE: {str(exc)}"


if __name__ == "__main__":
    response = ask_ollama(
        """
You are DataGuard AI, a data quality analyst.

A dbt run has these failures:

1. customers.email
   Test: email_format
   Failures: 1

2. customers.id
   Test: not_null
   Failures: 1

Explain:
- what each failure means
- likely causes
- potential impact
- recommended next action

Keep the answer concise and practical.
"""
    )

    print(response)