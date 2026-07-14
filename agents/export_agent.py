"""
Export Agent
"""

from datetime import datetime

from docx import Document

from reportlab.lib.styles import getSampleStyleSheet

from reportlab.platypus import SimpleDocTemplate, Paragraph


class ExportAgent:

    def __init__(

        self,

        question,

        answer,

        provider,

        model

    ):

        self.question = question

        self.answer = answer

        self.provider = provider

        self.model = model

        self.timestamp = datetime.now().strftime(

            "%Y-%m-%d %H:%M:%S"

        )

    def _content(self):

        return f"""AI Scientific Calculator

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

    def export_txt(

        self,

        filename

    ):

        with open(

            filename,

            "w",

            encoding="utf-8"

        ) as file:

            file.write(

                self._content()

            )

        return filename

    def export_markdown(

        self,

        filename

    ):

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

        with open(

            filename,

            "w",

            encoding="utf-8"

        ) as file:

            file.write(markdown)

        return filename

    def export_docx(

        self,

        filename

    ):

        document = Document()

        document.add_heading(

            "AI Scientific Calculator",

            0

        )

        document.add_heading(

            "Provider",

            level=1

        )

        document.add_paragraph(

            self.provider

        )

        document.add_heading(

            "Model",

            level=1

        )

        document.add_paragraph(

            self.model

        )

        document.add_heading(

            "Generated",

            level=1

        )

        document.add_paragraph(

            self.timestamp

        )

        document.add_heading(

            "Question",

            level=1

        )

        document.add_paragraph(

            self.question

        )

        document.add_heading(

            "Answer",

            level=1

        )

        document.add_paragraph(

            self.answer

        )

        document.save(filename)

        return filename

    def export_pdf(

        self,

        filename

    ):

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

        story.append(

            Paragraph(

                "<br/><b>Question</b>",

                styles["Heading2"]

            )

        )

        story.append(

            Paragraph(

                self.question,

                styles["Normal"]

            )

        )

        story.append(

            Paragraph(

                "<br/><b>Answer</b>",

                styles["Heading2"]

            )

        )

        story.append(

            Paragraph(

                self.answer,

                styles["Normal"]

            )

        )

        pdf.build(story)

        return filename