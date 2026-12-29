
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

file_path = "documents/employee_policy.pdf"

styles = getSampleStyleSheet()
doc = SimpleDocTemplate(file_path)

content = []

content.append(Paragraph("Employee Policy", styles["Title"]))
content.append(Spacer(1, 20))

content.append(Paragraph(
    "Employees must follow company attendance rules.",
    styles["Normal"]
))

content.append(Spacer(1, 15))

content.append(Paragraph(
    "Employees can apply for leave through the HR department.",
    styles["Normal"]
))

doc.build(content)

print("Employee policy PDF created successfully.")
