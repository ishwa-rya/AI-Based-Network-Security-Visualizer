from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph


def generate_report(
    filename,
    prediction,
    total_records,
    normal_count,
    attack_count,
    accuracy
):

    pdf = SimpleDocTemplate("Network_Security_Report.pdf")

    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>AI-Based Network Security Visualizer</b>", styles["Title"]))

    story.append(Paragraph("<br/>", styles["Normal"]))

    story.append(Paragraph(f"<b>Uploaded File:</b> {filename}", styles["BodyText"]))

    story.append(Paragraph(f"<b>Prediction:</b> {prediction}", styles["BodyText"]))

    story.append(Paragraph(f"<b>Total Records:</b> {total_records}", styles["BodyText"]))

    story.append(Paragraph(f"<b>Normal Traffic:</b> {normal_count}", styles["BodyText"]))

    story.append(Paragraph(f"<b>Attack Traffic:</b> {attack_count}", styles["BodyText"]))

    story.append(Paragraph(f"<b>Model Accuracy:</b> {accuracy}", styles["BodyText"]))

    pdf.build(story)

    return "Network_Security_Report.pdf"