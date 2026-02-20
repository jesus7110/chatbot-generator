from fastapi.testclient import TestClient
from main import app
from pathlib import Path

client = TestClient(app)

def test_upload():
    # Create a dummy pdf file
    dummy_pdf_path = Path("test_dummy.pdf")
    with open(dummy_pdf_path, "wb") as f:
        f.write(b"%PDF-1.4 dummy content")
    
    with open(dummy_pdf_path, "rb") as f:
        response = client.post(
            "/upload",
            files={"file": ("test_dummy.pdf", f, "application/pdf")}
        )
    
    print("Response Status Code:", response.status_code)
    print("Response JSON:", response.json())
    assert response.status_code == 200
    
    # Clean up
    dummy_pdf_path.unlink()

if __name__ == "__main__":
    test_upload()
    print("Test passed!")
