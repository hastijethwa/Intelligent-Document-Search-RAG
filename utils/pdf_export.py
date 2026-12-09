from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph
)
from reportlab.lib.styles import getSampleStyleSheet
from io import BytesIO


def create_pdf(
    question,
    answer,
    results
):

    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    story = []

    story.append(

        Paragraph(
            "<b>Intelligent Document Search System</b>",
            styles["Title"]
        )

    )

    story.append(

        Paragraph(
            "<br/><b>Question:</b>",
            styles["Heading2"]
        )

    )

    story.append(

        Paragraph(
            question,
            styles["BodyText"]
        )

    )

    story.append(

        Paragraph(
            "<br/><b>Answer:</b>",
            styles["Heading2"]
        )

    )

    story.append(

        Paragraph(
            answer.replace(
                "\n",
                "<br/>"
            ),
            styles["BodyText"]
        )

    )

    story.append(

        Paragraph(
            "<br/><b>Supporting Results</b>",
            styles["Heading2"]
        )

    )

    for i, result in enumerate(results, start=1):

        # ---------------------------------------
        # Research Dataset Result
        # ---------------------------------------

        if result.get("source") == "Research Dataset":

            text = (

                f"<b>Result {i}</b><br/>"

                f"<b>Source:</b> Research Dataset<br/>"

                f"<b>Title:</b> {result['title']}<br/>"

                f"<b>Authors:</b> {result['authors']}<br/>"

                f"<b>Category:</b> {result['category']}<br/>"

                f"<b>Similarity:</b> {result['similarity']}%<br/><br/>"

                f"{result['text']}"

            )

        # ---------------------------------------
        # Uploaded PDF Result
        # ---------------------------------------

        else:

            text = (

                f"<b>Result {i}</b><br/>"

                f"<b>Source:</b> Uploaded PDF<br/>"

                f"<b>Document:</b> {result['file_name']}<br/>"

                f"<b>Page:</b> {result['page']}<br/>"

                f"<b>Similarity:</b> {result['similarity']}%<br/><br/>"

                f"{result['text']}"

            )

        story.append(

            Paragraph(
                text,
                styles["BodyText"]
            )

        )

    doc.build(story)

    pdf = buffer.getvalue()

    buffer.close()

    return pdf