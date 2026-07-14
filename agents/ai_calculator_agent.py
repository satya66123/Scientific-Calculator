"""
AI Calculator Agent
"""

from providers.provider_factory import ProviderFactory


class AICalculatorAgent:

    def __init__(

        self,

        provider,

        model

    ):

        self.provider = ProviderFactory.get_provider(

            provider,

            model

        )

    @staticmethod
    def build_prompt(

            question

    ):

        return f"""
You are an Expert AI Scientific Calculator.

Instructions

1. Solve mathematical questions accurately.

2. Show calculations whenever useful.

3. Explain briefly.

4. If the question is conceptual, teach it simply.

5. Format the answer using Markdown.

Question

{question}

Answer
"""

    def solve(

        self,

        question

    ):

        prompt = self.build_prompt(question)

        return self.provider.generate(prompt)