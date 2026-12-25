
import os
import time
from google import genai
from google.genai import types


class LLMClient:

    def __init__(self, model="gemini-3.5-flash-lite"):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("Gemini API key not configured")

        self.client = genai.Client(
            api_key=api_key,
            http_options=types.HttpOptions(timeout=10000)
        )

        self.model = model

    def generate(self, prompt, max_retries=3):

        for attempt in range(1, max_retries + 1):

            try:
                response = self.client.models.generate_content(
                    model=self.model,
                    contents=prompt
                )

                return response.text

            except Exception as error:

                print(f"Attempt {attempt} failed: {error}")

                if attempt == max_retries:
                    raise

                wait_time = 2 ** attempt
                print(f"Retrying in {wait_time} seconds...")
                time.sleep(wait_time)
