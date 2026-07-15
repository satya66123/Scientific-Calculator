"""
Graph Agent
"""

import os
import re
from datetime import datetime

import numpy as np
import matplotlib.pyplot as plt

from sympy import (
    symbols,
    sympify,
    lambdify
)


class GraphAgent:

    def __init__(self):

        self.x = symbols("x")

        os.makedirs("graphs", exist_ok=True)

    ############################################################
    # Detect Graph Request
    ############################################################

    @staticmethod
    def is_graph_request(prompt):

        keywords = [

            "plot",

            "graph",

            "draw",

            "visualize"

        ]

        prompt = prompt.lower()

        return any(

            word in prompt

            for word in keywords

        )

    ############################################################
    # Parse Prompt
    ############################################################

    @staticmethod
    def parse_prompt(prompt):

        text = prompt.lower()

        text = text.replace("^", "**")

        text = text.replace("²", "**2")

        text = text.replace("³", "**3")

        text = re.sub(

            r"^(plot|graph|draw|visualize)\s+",

            "",

            text

        )

        start = -10

        end = 10

        match = re.search(

            r"in\s+the\s+interval\s*\(\s*(-?\d+\.?\d*)\s*,\s*(-?\d+\.?\d*)\s*\)",

            text

        )

        if match:

            start = float(match.group(1))

            end = float(match.group(2))

            text = re.sub(

                r"in\s+the\s+interval\s*\(.*?\)",

                "",

                text

            )

        expression = text.strip()

        return expression, start, end

    ############################################################
    # Plot Graph
    ############################################################

    def plot(

        self,

        expression,

        start=-10,

        end=10,

        points=500

    ):

        expression = expression.strip()

        expr = sympify(expression)

        func = lambdify(

            self.x,

            expr,

            modules=["numpy"]

        )

        xs = np.linspace(

            start,

            end,

            points

        )

        ys = func(xs)

        fig, ax = plt.subplots(

            figsize=(8,5)

        )

        ax.plot(

            xs,

            ys,

            linewidth=2,

            label=f"y = {expression}"

        )

        ########################################################

        ax.axhline(

            0,

            color="black",

            linewidth=1

        )

        ax.axvline(

            0,

            color="black",

            linewidth=1

        )

        ########################################################

        ax.grid(

            True,

            linestyle="--",

            alpha=0.5

        )

        ########################################################

        ax.set_xlabel("x")

        ax.set_ylabel("y")

        ax.set_title(

            f"Graph of {expression}"

        )

        ax.legend()

        ########################################################

        ax.set_xlim(

            start,

            end

        )

        ymin = np.nanmin(ys)

        ymax = np.nanmax(ys)

        padding = (

            ymax - ymin

        ) * 0.10

        if padding == 0:

            padding = 1

        ax.set_ylim(

            ymin - padding,

            ymax + padding

        )

        ########################################################

        plt.tight_layout()

        timestamp = datetime.now().strftime(

            "%Y%m%d_%H%M%S"

        )

        graph_file = os.path.join(

            "graphs",

            f"graph_{timestamp}.png"

        )

        fig.savefig(
            graph_file,
            dpi=300,
            bbox_inches="tight"
        )

        graph_file = os.path.abspath(graph_file)

        return fig, graph_file