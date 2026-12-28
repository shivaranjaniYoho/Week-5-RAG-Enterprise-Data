
from docx import Document
import pandas as pd
import json
import os

os.makedirs("output", exist_ok=True)


# Word document parsing
def parse_word(file_path):
    doc = Document(file_path)

    print("\n----- WORD DOCUMENT -----")

    headings = 0
    word_tables = []

    for paragraph in doc.paragraphs:
        text = paragraph.text.strip()
        style = paragraph.style.name

        if text:
            print(f"Style: {style} | Text: {text}")

            if style.startswith("Heading"):
                headings += 1

    for table_number, table in enumerate(doc.tables, start=1):
        print(f"\nTable {table_number}")

        rows = []
        headers = []

        for r in range(len(table.rows)):
            row_data = []

            for c in range(len(table.columns)):
                value = table.cell(r, c).text.strip()
                row_data.append(value if value else "")

            if r == 0:
                headers = row_data
            else:
                record = {}

                for index, header in enumerate(headers):
                    key = header if header else f"Column_{index + 1}"
                    value = row_data[index] if index < len(row_data) else ""
                    record[key] = value

                rows.append(record)

        word_tables.append(rows)
        print("Table records:", rows)

    print(f"\nHeadings found: {headings} | Tables: {len(doc.tables)}")

    return word_tables


# Excel document parsing
def parse_excel(file_path):
    sheets = pd.read_excel(file_path, sheet_name=None)

    print("\n----- EXCEL DOCUMENT -----")

    all_sentences = []

    for sheet_name, dataframe in sheets.items():
        print(f"\nSheet: {sheet_name} | Shape: {dataframe.shape}")

        dataframe = dataframe.fillna("")

        for _, row in dataframe.iterrows():
            values = {}

            for column in dataframe.columns:
                value = row[column]

                if isinstance(value, str):
                    value = value.strip()

                if value != "":
                    values[column] = value

            if values:
                if all(key in values for key in ["Employee", "Department", "Salary"]):
                    sentence = (
                        f"Employee {values['Employee']} in "
                        f"{values['Department']} earns {values['Salary']}."
                    )

                elif all(key in values for key in ["Employee", "Leave Type", "Days"]):
                    sentence = (
                        f"Employee {values['Employee']} has "
                        f"{values['Days']} days of {values['Leave Type']}."
                    )

                else:
                    sentence = ", ".join(
                        f"{key}: {value}" for key, value in values.items()
                    )

                all_sentences.append(sentence)
                print(sentence)

    return all_sentences


# Main program
word_file = "documents/employee_data.docx"
excel_file = "documents/employee_data.xlsx"

word_results = parse_word(word_file)
excel_results = parse_excel(excel_file)

with open("output/word_tables.json", "w", encoding="utf-8") as file:
    json.dump(word_results, file, indent=4, ensure_ascii=False)

with open("output/excel_rag_sentences.json", "w", encoding="utf-8") as file:
    json.dump(excel_results, file, indent=4, ensure_ascii=False)

print("\n----- COMPLETED -----")
print("Word tables saved successfully.")
print("Excel RAG sentences saved successfully.")
print("Total Excel sentences:", len(excel_results))
