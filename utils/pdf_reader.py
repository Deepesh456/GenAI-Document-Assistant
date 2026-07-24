from pypdf import PdfReader


def read_pdf(uploaded_files):
    """
    Reads one or more uploaded PDF files and returns
    all extracted text as a single string.
    """

    text = ""

    for uploaded_file in uploaded_files:

        pdf_reader = PdfReader(uploaded_file)

        for page in pdf_reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text