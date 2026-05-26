import fitz
from docx import Document


def extract_text_from_pdf(uploaded_file):
    """
    Extract text from PDF or DOCX
    """
    try:
        file_name = uploaded_file.name.lower()

        if file_name.endswith(".pdf"):
            pdf_bytes = uploaded_file.read()
            doc = fitz.open(stream=pdf_bytes, filetype="pdf")

            full_text = ""

            for page in doc:
                full_text += page.get_text("text")

            doc.close()
            return full_text

        elif file_name.endswith(".docx"):
            document = Document(uploaded_file)
            full_text = "\n".join([para.text for para in document.paragraphs])
            return full_text

        else:
            raise Exception("Unsupported file format")

    except Exception as e:
        raise Exception(f"Document extraction failed: {str(e)}")