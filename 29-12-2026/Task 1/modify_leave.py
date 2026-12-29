
from docx import Document

# Open existing leave document
doc = Document("documents/leave.docx")

# Add new information
doc.add_paragraph(
    "Employees can also apply for emergency leave with manager approval."
)

# Save changes
doc.save("documents/leave.docx")

print("Leave document updated successfully!")
