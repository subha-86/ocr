from fastapi import FastAPI, UploadFile, File
from PIL import Image
import pytesseract
import io
from pdf2image import convert_from_bytes

app = FastAPI()

# OCR for image
def extract_image(file_bytes):
    image = Image.open(io.BytesIO(file_bytes))
    return pytesseract.image_to_string(image)

# OCR for PDF
def extract_pdf(file_bytes):
    images = convert_from_bytes(file_bytes)
    text = ""
    for img in images:
        text += pytesseract.image_to_string(img) + "\n"
    return text

@app.post("/extract")
async def extract(file: UploadFile = File(...)):
    content = await file.read()

    if file.content_type.startswith("image"):
        text = extract_image(content)

    elif file.content_type == "application/pdf":
        text = extract_pdf(content)

    else:
        return {"error": "Unsupported file"}

    return {
        "filename": file.filename,
        "text": text
    }