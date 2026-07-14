"""
Ollama Provider
"""

import requests

from providers.base_provider import BaseProvider


class OllamaProvider(BaseProvider):

    def __init__(

        self,

        host="http://localhost:11434",

        model="qwen3:8b"

    ):

        self.host = host
        self.model = model

    def generate(self, prompt):

        try:

            url = f"{self.host}/api/generate"

            payload = {

                "model": self.model,

                "prompt": prompt,

                "stream": False

            }

            print("=" * 50)
            print("URL:", url)
            print("MODEL:", self.model)
            print("PROMPT:", prompt)
            print("=" * 50)

            response = requests.post(

                url,

                json=payload,

                timeout=120

            )

            print("STATUS:", response.status_code)
            print("TEXT:", response.text)

            response.raise_for_status()

            data = response.json()

            print(data)

            return data.get("response", "No response field returned.")

        except Exception as e:

            print("OLLAMA ERROR:", e)

            raise

    def list_models(self):

        url = f"{self.host}/api/tags"

        response = requests.get(url)

        response.raise_for_status()

        models = response.json()["models"]

        return [m["name"] for m in models]