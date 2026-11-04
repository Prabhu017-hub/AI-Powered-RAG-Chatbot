from io import BytesIO
import unittest

import pandas as pd
from pypdf import PdfWriter

from document_processor import process_document


class DocumentProcessorTests(unittest.TestCase):

    def test_process_excel_reads_rows_and_source_metadata(self):
        excel_file = BytesIO()
        with pd.ExcelWriter(excel_file, engine="openpyxl") as writer:
            pd.DataFrame([{"topic": "RAG", "status": "ready"}]).to_excel(
                writer,
                sheet_name="Overview",
                index=False
            )

        uploaded_file = BytesIO(excel_file.getvalue())
        uploaded_file.name = "sample.xlsx"

        documents = process_document(uploaded_file)

        self.assertEqual(len(documents), 1)
        self.assertIn("topic: RAG", documents[0].page_content)
        self.assertEqual(documents[0].metadata["source"], "sample.xlsx")
        self.assertEqual(documents[0].metadata["sheet"], "Overview")
        self.assertEqual(documents[0].metadata["row"], 2)

    def test_process_pdf_skips_pages_without_text(self):
        pdf_file = BytesIO()
        writer = PdfWriter()
        writer.add_blank_page(width=72, height=72)
        writer.write(pdf_file)

        uploaded_file = BytesIO(pdf_file.getvalue())
        uploaded_file.name = "blank.pdf"

        self.assertEqual(process_document(uploaded_file), [])

    def test_process_document_rejects_unsupported_file(self):
        uploaded_file = BytesIO(b"content")
        uploaded_file.name = "notes.txt"

        with self.assertRaisesRegex(ValueError, "Unsupported file format"):
            process_document(uploaded_file)


if __name__ == "__main__":
    unittest.main()
