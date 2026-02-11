import pytesseract
import os
from pdf2image import convert_from_path
from PIL import Image


pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


os.environ['TESSDATA_PREFIX'] = r"C:\Program Files\Tesseract-OCR\tessdata"


POPPLER_PATH = r"C:\poppler-24.08.0\Library\bin"


def extract_text_image(image_path):
    """
    image_path : chemin vers l'image ou un UploadedFile Streamlit
    """
    if hasattr(image_path, "read"):  
        image = Image.open(image_path)
    else:
        image = Image.open(image_path)
    
    
    text = pytesseract.image_to_string(image, lang='fra')
    return text


def extract_text_pdf(pdf_path, dpi=300):
    """
    pdf_path : chemin vers le PDF ou UploadedFile Streamlit
    dpi : résolution pour la conversion en image
    """
    if hasattr(pdf_path, "read"):  
        temp_pdf = "temp_uploaded.pdf"
        with open(temp_pdf, "wb") as f:
            f.write(pdf_path.read())
        pdf_path = temp_pdf

    
    pages = convert_from_path(pdf_path, dpi=dpi, poppler_path=POPPLER_PATH)

    
    full_text = ""
    for i, page in enumerate(pages, start=1):
        page_text = pytesseract.image_to_string(page, lang='fra')
        full_text += f"\n\n--- Page {i} ---\n{page_text}"

    return full_text


if __name__ == "__main__":
    
    image_text = extract_text_image("exemple_image.jpg")
    print("Texte extrait de l'image :\n", image_text[:500], "...")  # Affiche un extrait

    pdf_text = extract_text_pdf("exemple_document.pdf")
    print("\nTexte extrait du PDF :\n", pdf_text[:500], "...")  # Affiche un extrait
