import os
from fastapi import FastAPI, File, UploadFile
from dotenv import load_dotenv
from config.fileController import upload_pdf_file

# Load environment variables from .env file
load_dotenv()

app = FastAPI()

@app.get("/health")
def health_check():
    """
    Health check endpoint to verify the server is running.
    """
    return {
        "status": "ok",
        "env": os.getenv("ENV"),
        "port": os.getenv("PORT")
    }


# @app.get("/pdf-extractor") REST API Endopint -> upload PDF (upto 100 MB) -> extract text + pictures + Charts -> vectorise -> store in vectore database + metadata in db 

@app.post("/upload")
def upload(file: UploadFile = File(...)):
    """
    Endpoint to upload a PDF file. 
    """
    return upload_pdf_file(file)



if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)
