from fastapi import APIRouter, UploadFile, File, HTTPException
import os
from fastapi import Depends
from app.auth.auth_bearer import JWTBearer
from app.services.ocr_service import extract_text
from app.services.llm_service import structure_marksheet
from app.schemas.response_schema import MarksheetResponse
from app.utils.pdf_utils import pdf_to_images

router = APIRouter()

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@router.post(
    "/extract",
    response_model=dict,
    dependencies=[Depends(JWTBearer())]
)
async def extract_marksheet(file: UploadFile = File(...)):

    valid_formats = [
        "image/jpeg",
        "image/png",
        "application/pdf"
    ]

    if file.content_type not in valid_formats:
        raise HTTPException(
            status_code=400,
            detail="Only JPG, PNG and PDF allowed"
        )

    file_path = f"{UPLOAD_FOLDER}/{file.filename}"

    contents = await file.read()

    max_size = 10 * 1024 * 1024
    if len(contents) > max_size:
        raise HTTPException(
            status_code=400,
            detail="File size exceeds 10 MB"
        )

    with open(file_path, "wb") as f:
        f.write(contents)

    if file.content_type == "application/pdf":

        image_paths = pdf_to_images(file_path)

        final_text = ""

        for image_path in image_paths:
            final_text += extract_text(image_path) + "\n"

            text = final_text
    else:
        text = extract_text(file_path)

    try:

        extracted_result = structure_marksheet(text)

        return {
            "filename": file.filename,
            "data": extracted_result
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )