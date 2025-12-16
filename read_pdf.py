import pdfplumber


# open pdf file and return the text
def get_pdf_text(resume):
    with pdfplumber.open(resume) as pdf:
        first_page = pdf.pages[0]
        text = first_page.extract_text()

    return text
