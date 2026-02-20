import os
import shutil
from pathlib import Path
from fastapi import UploadFile, HTTPException
from models import fileModel

PROJECT_ROOT = Path(__file__).parent.parent.parent
UPLOAD_DIR = PROJECT_ROOT / "data" / "upload"

def upload_pdf_file(file: UploadFile):
    """
    Saves the uploaded PDF to data/upload and updates the database via fileModel.
    Sets the source to 'User-Uploaded'.
    """
    if not file.filename.lower().endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")

    # Ensure the upload directory exists
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    
    file_path = UPLOAD_DIR / file.filename
    
    # Save the file to disk
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    # Save the file record to the database
    file_id = fileModel.create_file(
        name=file.filename,
        path=str(file_path),
        description="",
        source="User-Uploaded",
        metadata=""
    )
    
    return {
        "message": "File uploaded successfully",
        "id": file_id,
        "name": file.filename,
        "path": str(file_path),
        "source": "User-Uploaded"
    }
