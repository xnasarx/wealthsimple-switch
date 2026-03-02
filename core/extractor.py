import pdfplumber
import json
from core.llm import extract_funds_from_text

def extract_pdf(file):

    try:
        text = ""
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""

        json_str = extract_funds_from_text(text)
        parsed = json.loads(json_str)

        return parsed

    except Exception as e:
        raise Exception(f"Extraction failed: {str(e)}")