"""
Provider Factory
"""

from providers.ollama_provider import OllamaProvider

from providers.openai_provider import OpenAIProvider

from providers.anthropic_provider import AnthropicProvider


class ProviderFactory:

    @staticmethod
    def get_provider(

        provider,

        model

    ):

        if provider == "Ollama":

            return OllamaProvider(

                model=model

            )

        elif provider == "OpenAI":

            return OpenAIProvider()

        elif provider == "Anthropic":

            return AnthropicProvider()

        raise ValueError(

            f"Unknown Provider : {provider}"

        )