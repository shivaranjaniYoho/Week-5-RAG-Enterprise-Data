
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet

file_path = "documents/hr_policy.pdf"

styles = getSampleStyleSheet()
doc = SimpleDocTemplate(file_path)

content = []

# Page 1
content.append(Paragraph("HR Policy Handbook", styles["Title"]))
content.append(Spacer(1, 20))
content.append(Paragraph("Employee Information and HR Guidelines", styles["Normal"]))
content.append(PageBreak())

# Page 2
content.append(Paragraph("Leave Policy", styles["Heading1"]))
content.append(Paragraph(
    "Employees must follow the company leave application process.",
    styles["Normal"]
))
content.append(PageBreak())

# Page 3
content.append(Paragraph("Attendance Policy", styles["Heading1"]))
content.append(Paragraph(
    "Employees are expected to follow their assigned working hours.",
    styles["Normal"]
))
content.append(PageBreak())

# Page 4
content.append(Paragraph("Salary Revision Policy", styles["Heading1"]))
content.append(Spacer(1, 15))
content.append(Paragraph(
    "The salary revision cycle is annual. "
    "Salary revisions are reviewed by the HR department "
    "based on employee performance and company policy.",
    styles["Normal"]
))

doc.build(content)

print("HR policy PDF created successfully.")
