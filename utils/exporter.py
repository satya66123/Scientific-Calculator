"""
utils/exporter.py

History Export Utilities
"""

import json
import csv
import io


class Exporter:

    @staticmethod
    def export_txt(history):

        lines = []

        for item in history:

            lines.append(
                f"[{item['timestamp']}] "
                f"{item['expression']} = {item['result']}"
            )

        return "\n".join(lines)

    @staticmethod
    def export_json(history):

        return json.dumps(
            history,
            indent=4
        )

    @staticmethod
    def export_csv(history):

        output = io.StringIO()

        writer = csv.writer(output)

        writer.writerow(
            [
                "Timestamp",
                "Expression",
                "Result"
            ]
        )

        for item in history:

            writer.writerow(
                [
                    item["timestamp"],
                    item["expression"],
                    item["result"]
                ]
            )

        return output.getvalue()

    @staticmethod
    def export_markdown(history):

        md = "# Calculator History\n\n"

        md += "| Time | Expression | Result |\n"
        md += "|------|------------|--------|\n"

        for item in history:

            md += (
                f"| {item['timestamp']} | "
                f"{item['expression']} | "
                f"{item['result']} |\n"
            )

        return md

    @staticmethod
    def export_markdown1(history):

        md = "# Calculator History\n\n"

        md += "| Time | Expression | Result |\n"

        md += "|------|------------|--------|\n"

        for item in history:
            md += (

                f"| {item['timestamp']} | "

                f"{item['expression']} | "

                f"{item['result']} |\n"

            )

        return md