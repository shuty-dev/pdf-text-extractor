from pdfminer.high_level import extract_text


def extract_text_from_pdf(pdf_path: str) -> str:
    """Extract text from a PDF file using pdfminer.six.

    Args:
        pdf_path (str): Path to the PDF file.
    Returns:

        str: Extracted text from the PDF.
    """
    return extract_text(pdf_path)
