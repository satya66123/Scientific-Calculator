"""
History Agent

Stores AI Calculator History
"""

from datetime import datetime


class HistoryAgent:

    def __init__(self):

        self.history = []

    def add(

        self,

        question,

        answer,

        provider,

        model

    ):

        self.history.append(

            {

                "question": question,

                "answer": answer,

                "provider": provider,

                "model": model,

                "timestamp": datetime.now().strftime(

                    "%Y-%m-%d %H:%M:%S"

                )

            }

        )

    def get_all(self):

        return self.history

    def clear(self):

        self.history.clear()

    def total(self):

        return len(self.history)