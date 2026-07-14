"""
OpenAI Provider
"""

from providers.base_provider import BaseProvider


class OpenAIProvider(BaseProvider):

    def __init__(

        self,

        api_key=""

    ):

        self.api_key = api_key

    def generate(self, prompt):

        return "OpenAI Provider Coming Soon..."

    def list_models(self):

        return [

            "gpt-5.5"

        ]