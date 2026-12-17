
import os
import re
from pypdf import PdfReader
from docx import Document


class DocumentProcessor:

    def extract_text(self, file_path):

        extension = os.path.splitext(file_path)[1].lower()

        if extension == ".pdf":
            text = self.read_pdf(file_path)

        elif extension == ".docx":
            text = self.read_docx(file_path)

        elif extension == ".txt":
            text = self.read_txt(file_path)

        else:
            raise ValueError("Unsupported file format")

        return self.clean_text(text)

    def read_pdf(self, file_path):

        reader = PdfReader(file_path)

        text = ""

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        return text

    def read_docx(self, file_path):

        document = Document(file_path)

        text = ""

        for paragraph in document.paragraphs:
            text += paragraph.text + "\n"

        return text

    def read_txt(self, file_path):

        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()

    def clean_text(self, text):

        # Normalize line endings
        text = text.replace("\r\n", "\n").replace("\r", "\n")

        # Replace non-breaking spaces
        text = text.replace("\u00a0", " ")

        # Remove unwanted control characters
        text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", "", text)

        # Remove extra spaces and tabs
        text = re.sub(r"[ \t]+", " ", text)

        # Remove spaces at the beginning and end of each line
        lines = [line.strip() for line in text.split("\n")]

        text = "\n".join(lines)

        # Reduce multiple blank lines
        text = re.sub(r"\n{3,}", "\n\n", text)

        return text.strip()


if __name__ == "__main__":

    processor = DocumentProcessor()

    print("Document Processor Ready!")
    print("Supported formats: PDF, DOCX, TXT")
    print("Text Cleaning: Enabled")
