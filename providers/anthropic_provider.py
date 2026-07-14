"""
Anthropic Provider
"""

from providers.base_provider import BaseProvider


class AnthropicProvider(BaseProvider):

    def __init__(

        self,

        api_key=""

    ):

        self.api_key = api_key

    def generate(self, prompt):

        return "Anthropic Provider Coming Soon..."

    def list_models(self):

        return [

            "claude-sonnet"

        ]