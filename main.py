from modules.supported_pdfminer import extract_text_from_pdf as pdfminer_extract_text
from modules.supported_pymupdf import extract_text_from_pdf as pymupdf_extract_text

pdf_path = "data/dummy_1.pdf"

pdfminer_text = pdfminer_extract_text(pdf_path)
print("--- PDFMiner Text ---")
print(pdfminer_text)

pymupdf_text = pymupdf_extract_text(pdf_path)
print("--- PyMuPDF Text ---")
print(pymupdf_text)
