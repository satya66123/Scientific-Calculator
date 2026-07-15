"""
Export Agent
"""

from datetime import datetime
import os

from docx import Document
from docx.shared import Inches

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Image,
    Spacer
)


class ExportAgent:

    def __init__(

        self,

        question,

        answer,

        provider,

        model,

        graph_file=None

    ):

        self.question = question

        self.answer = answer

        self.provider = provider

        self.model = model

        self.graph_file = graph_file

        self.timestamp = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

    def _content(self):

        content = f"""AI Scientific Calculator

Provider : {self.provider}

Model : {self.model}

Generated : {self.timestamp}

----------------------------------------

Question

{self.question}

----------------------------------------

Answer

{self.answer}
"""

        if self.graph_file:

            content += f"""

----------------------------------------

Graph

{self.graph_file}
"""

        return content

    #####################################################
    # TXT
    #####################################################

    def export_txt(self, filename):

        with open(
            filename,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(self._content())

        return filename

    #####################################################
    # Markdown
    #####################################################

    def export_markdown(self, filename):

        markdown = f"""# AI Scientific Calculator

## Provider

{self.provider}

## Model

{self.model}

## Generated

{self.timestamp}

---

## Question

{self.question}

---

## Answer

{self.answer}
"""

        if self.graph_file:

            graph_name = os.path.basename(self.graph_file)

            markdown += f"""

---

## Graph

![Graph]({"graphs/"+graph_name})
"""

        with open(
            filename,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(markdown)

        return filename

    #####################################################
    # DOCX
    #####################################################

    def export_docx(self, filename):

        document = Document()

        document.add_heading(
            "AI Scientific Calculator",
            level=0
        )

        document.add_heading(
            "Provider",
            level=1
        )

        document.add_paragraph(self.provider)

        document.add_heading(
            "Model",
            level=1
        )

        document.add_paragraph(self.model)

        document.add_heading(
            "Generated",
            level=1
        )

        document.add_paragraph(self.timestamp)

        document.add_heading(
            "Question",
            level=1
        )

        document.add_paragraph(self.question)

        document.add_heading(
            "Answer",
            level=1
        )

        document.add_paragraph(self.answer)

        if self.graph_file and os.path.exists(self.graph_file):

            document.add_heading(
                "Graph",
                level=1
            )

            document.add_picture(
                self.graph_file,
                width=Inches(6)
            )

        document.save(filename)

        return filename

    #####################################################
    # PDF
    #####################################################

    def export_pdf(self, filename):

        styles = getSampleStyleSheet()

        pdf = SimpleDocTemplate(filename)

        story = []

        story.append(
            Paragraph(
                "<b>AI Scientific Calculator</b>",
                styles["Title"]
            )
        )

        story.append(
            Paragraph(
                f"<b>Provider:</b> {self.provider}",
                styles["Normal"]
            )
        )

        story.append(
            Paragraph(
                f"<b>Model:</b> {self.model}",
                styles["Normal"]
            )
        )

        story.append(
            Paragraph(
                f"<b>Generated:</b> {self.timestamp}",
                styles["Normal"]
            )
        )

        story.append(Spacer(1, 12))

        story.append(
            Paragraph(
                "<b>Question</b>",
                styles["Heading2"]
            )
        )

        story.append(
            Paragraph(
                self.question,
                styles["Normal"]
            )
        )

        story.append(Spacer(1, 12))

        story.append(
            Paragraph(
                "<b>Answer</b>",
                styles["Heading2"]
            )
        )

        story.append(
            Paragraph(
                self.answer,
                styles["Normal"]
            )
        )

        if self.graph_file and os.path.exists(self.graph_file):

            story.append(Spacer(1, 20))

            story.append(
                Paragraph(
                    "<b>Graph</b>",
                    styles["Heading2"]
                )
            )

            story.append(
                Image(
                    self.graph_file,
                    width=450,
                    height=300
                )
            )

        pdf.build(story)

        return filename