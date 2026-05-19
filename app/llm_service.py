import requests
import os
from dotenv import load_dotenv
load_dotenv()

class LLMService:
    def __init__(self):
        self.api_key = os.getenv("SARVAM_API_KEY")
        self.url = "https://api.sarvam.ai/v1/chat/completions"

    def generate(self, prompt, temperature=0.3):
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        payload = {
            "model": "sarvam-105b",  # change if needed
            "messages": [
                {"role": "system", "content": "You are HireProPlus, an AI recruiter."},
                {"role": "user", "content": prompt}
            ],
            "temperature": temperature
        }

        response = requests.post(self.url, json=payload, headers=headers)

        if response.status_code != 200:
            raise Exception(f"API Error: {response.text}")

        return response.json()["choices"][0]["message"]["content"]

    def generate_with_retry(self, prompt, temperature=0.3, max_retries=3):
        import time
        for attempt in range(max_retries):
            try:
                return self.generate(prompt, temperature)
            except Exception as e:
                if attempt == max_retries - 1:
                    raise e
                time.sleep(2 ** attempt)  # Exponential backoff
