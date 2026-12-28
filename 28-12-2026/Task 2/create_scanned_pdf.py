
from PIL import Image, ImageDraw, ImageFont
import fitz
import textwrap
import os

os.makedirs("documents", exist_ok=True)

# Sample policy content
pages = [
    {
        "heading": "Leave Policy",
        "text": "Employees can apply for casual leave, sick leave and earned leave. Leave requests should be submitted to the reporting manager for approval. Employees should inform their manager before taking leave."
    },
    {
        "heading": "Attendance Policy",
        "text": "Employees must mark their attendance every working day. Late arrivals should be informed to the reporting manager. Employees are expected to follow the company's working hours."
    }
]

# Create a PDF
pdf = fitz.open()

for page_number, data in enumerate(pages, start=1):

    # Create a white page image
    image = Image.new("RGB", (1240, 1754), "white")
    draw = ImageDraw.Draw(image)

    # Load fonts
    heading_font = ImageFont.truetype(
        r"C:\Windows\Fonts\arial.ttf", 48
    )
    normal_font = ImageFont.truetype(
        r"C:\Windows\Fonts\arial.ttf", 32
    )

    # Write heading
    draw.text(
        (100, 150),
        data["heading"],
        fill="black",
        font=heading_font
    )

    # Write paragraph
    lines = textwrap.wrap(data["text"], width=55)

    y_position = 280

    for line in lines:
        draw.text(
            (100, y_position),
            line,
            fill="black",
            font=normal_font
        )
        y_position += 65

    # Save image temporarily
    image_path = f"output/scanned_page_{page_number}.png"
    image.save(image_path)

    # Insert image into PDF (no selectable text)
    page = pdf.new_page(width=595, height=842)
    page.insert_image(page.rect, filename=image_path)

# Save scanned PDF
pdf.save("documents/scanned_policy.pdf")
pdf.close()

print("Scanned PDF created successfully!")
print("Total pages:", len(pages))
