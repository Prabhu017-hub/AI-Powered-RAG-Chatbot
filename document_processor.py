import pandas as pd
from pypdf import PdfReader
from langchain_core.documents import Document
from io import BytesIO


def process_pdf(uploaded_file):

    documents = []

    pdf_reader = PdfReader(BytesIO(uploaded_file.getvalue()))

    for page_number, page in enumerate(pdf_reader.pages, start=1):

        text = page.extract_text() or ""

        if text.strip():

            document = Document(
                page_content=text,
                metadata={
                    "source": uploaded_file.name,
                    "page": page_number,
                    "file_type": "PDF"
                }
            )

            documents.append(document)

    return documents


def process_excel(uploaded_file):

    documents = []

    excel_data = pd.read_excel(
        BytesIO(uploaded_file.getvalue()),
        sheet_name=None
    )

    for sheet_name, dataframe in excel_data.items():

        for row_number, row in dataframe.iterrows():

            row_text = ", ".join(
                f"{column}: {value}"
                for column, value in row.items()
                if pd.notna(value)
            )

            if row_text.strip():

                document = Document(
                    page_content=row_text,
                    metadata={
                        "source": uploaded_file.name,
                        "sheet": sheet_name,
                        "row": int(row_number) + 2,
                        "file_type": "Excel"
                    }
                )

                documents.append(document)

    return documents


def process_document(uploaded_file):

    file_name = uploaded_file.name.lower()

    if file_name.endswith(".pdf"):

        return process_pdf(uploaded_file)

    elif file_name.endswith((".xlsx", ".xls")):

        return process_excel(uploaded_file)

    else:

        raise ValueError("Unsupported file format")