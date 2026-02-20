import os
from fastapi import FastAPI
from dotenv import load_dotenv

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




if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)
