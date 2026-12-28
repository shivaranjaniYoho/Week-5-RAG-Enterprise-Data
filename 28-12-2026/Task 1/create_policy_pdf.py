
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER

file_path = "documents/company_policy.pdf"

doc = SimpleDocTemplate(file_path, pagesize=A4)

styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    "TitleStyle",
    parent=styles["Title"],
    alignment=TA_CENTER,
    fontSize=22
)

heading_style = ParagraphStyle(
    "HeadingStyle",
    parent=styles["Heading1"],
    fontSize=18,
    spaceAfter=15
)

normal_style = styles["BodyText"]

story = []

pages = [
    ("Company Policy", "This document explains the general policies followed by ABC Technologies. All employees should read and follow these guidelines."),
    ("Introduction", "ABC Technologies provides software services to customers. Employees are expected to maintain professional behaviour and follow company rules."),
    ("Leave Policy", "Employees can apply for casual leave, sick leave and earned leave. Leave requests should be submitted to the reporting manager for approval."),
    ("Working Hours", "The normal working hours are from 9 AM to 6 PM. Employees should complete their daily work and follow the attendance rules."),
    ("Attendance", "Employees must mark their attendance every working day. Late arrivals should be informed to the reporting manager."),
    ("Work From Home", "Employees can request work from home with manager approval. They should remain available during working hours."),
    ("Code of Conduct", "Employees should communicate respectfully with colleagues and customers. Company information must be handled carefully."),
    ("Salary Policy", "Salary is paid every month. Employees can contact the HR department if they have questions about salary details."),
    ("Performance Review", "Employee performance is reviewed periodically. Managers provide feedback and discuss improvement opportunities."),
    ("Training Policy", "Employees are encouraged to attend training sessions and improve their technical and communication skills."),
    ("Security Policy", "Employees should use strong passwords and avoid sharing confidential company information with others."),
    ("Conclusion", "All employees are responsible for understanding and following the company policies. Contact HR for further clarification.")
]

for heading, content in pages:
    story.append(Paragraph(heading, title_style if heading == "Company Policy" else heading_style))
    story.append(Spacer(1, 15))
    story.append(Paragraph(content, normal_style))
    story.append(PageBreak())

doc.build(story)

print("Policy PDF created successfully!")
