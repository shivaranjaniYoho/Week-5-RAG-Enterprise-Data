from pptx import Presentation
import os

os.makedirs("documents", exist_ok=True)

presentation = Presentation()

slide = presentation.slides.add_slide(
    presentation.slide_layouts[1]
)
slide.shapes.title.text = "Employee Training"
slide.placeholders[1].text = "Welcome to ABC Technologies."

slide = presentation.slides.add_slide(
    presentation.slide_layouts[1]
)
slide.shapes.title.text = "Company Policy"
slide.placeholders[1].text = "Employees should follow company policies."

presentation.save("documents/sample_presentation.pptx")

print("PowerPoint sample created successfully!")