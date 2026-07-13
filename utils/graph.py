"""
utils/graph.py

Graph Plotting Utilities
"""

import os
import tempfile

import numpy as np
import matplotlib.pyplot as plt

from sympy import sympify
from sympy import lambdify
from sympy import symbols


class GraphCalculator:

    def __init__(self):

        self.x = symbols("x")

    # ----------------------------------------

    def plot(
            self,
            expression: str,
            start: float = -10,
            end: float = 10,
            points: int = 500,
            grid: bool = True
    ):

        expr = sympify(expression)

        func = lambdify(
            self.x,
            expr,
            "numpy"
        )

        x_values = np.linspace(
            start,
            end,
            points
        )

        y_values = func(x_values)

        fig, ax = plt.subplots(
            figsize=(9, 5)
        )

        ax.plot(
            x_values,
            y_values,
            linewidth=2,
            label=f"y = {expression}"
        )

        ax.set_title(
            "Function Graph"
        )

        ax.set_xlabel("x")

        ax.set_ylabel("y")

        if grid:
            ax.grid(True)

        ax.legend()

        return fig

    # ----------------------------------------

    def save(
            self,
            figure,
            filename="graph.png"
    ):

        figure.savefig(
            filename,
            dpi=300,
            bbox_inches="tight"
        )

        return filename

    # ----------------------------------------

    def temporary_image(
            self,
            figure
    ):

        path = os.path.join(
            tempfile.gettempdir(),
            "graph.png"
        )

        figure.savefig(
            path,
            dpi=300,
            bbox_inches="tight"
        )

        return path

    # ----------------------------------------

    def close(
            self,
            figure
    ):

        plt.close(figure)