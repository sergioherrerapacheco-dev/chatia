import os
import requests


API_URL = "https://integrate.api.nvidia.com/v1/chat/completions"


def generate_llm_response(messages):

    headers = {
        "Authorization": f"Bearer {os.getenv('NVIDIA_API_KEY')}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": "google/gemma-2-2b-it",
        "messages": messages,
        "temperature": 0.7,
        "top_p": 0.9,
        "max_tokens": 1024,
    }

    response = requests.post(
        API_URL,
        headers=headers,
        json=payload,
    )

    response.raise_for_status()

    data = response.json()

    return data['choices'][0]['message']['content']
