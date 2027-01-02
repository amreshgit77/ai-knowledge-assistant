import pymupdf


def extract_text_from_pdf(file_path: str) -> str:
    """
    Extract text from all pages of a PDF document.
    """

    extracted_pages = []

    with pymupdf.open(file_path) as pdf_document:
        for page in pdf_document:
            page_text = page.get_text()
            extracted_pages.append(page_text)

    return "\n".join(extracted_pages)

