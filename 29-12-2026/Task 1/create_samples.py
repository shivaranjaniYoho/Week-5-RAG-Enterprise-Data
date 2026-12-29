
from reportlab.pdfgen import canvas
from docx import Document
from openpyxl import Workbook

# Create policy PDF
pdf = canvas.Canvas("documents/policy.pdf")
pdf.drawString(100, 750, "Company Policy")
pdf.drawString(100, 720, "Employees must follow company rules.")
pdf.drawString(100, 690, "Office hours are from 9 AM to 6 PM.")
pdf.save()

# Create leave DOCX
doc = Document()
doc.add_heading("Leave Policy", level=1)
doc.add_paragraph("Employees can apply for casual leave.")
doc.add_paragraph("Leave approval must be obtained from the manager.")
doc.add_paragraph("Sick leave requires proper information.")
doc.save("documents/leave.docx")

# Create Excel file
workbook = Workbook()
sheet = workbook.active
sheet.title = "Employee Details"

sheet.append(["Employee ID", "Name", "Department"])
sheet.append([101, "Rahul", "IT"])
sheet.append([102, "Priya", "HR"])
sheet.append([103, "Arun", "Finance"])

workbook.save("documents/new.xlsx")

print("Sample documents created successfully!")
