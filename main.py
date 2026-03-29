from fastapi import FastAPI, File, UploadFile, HTTPException
from contextlib import asynccontextmanager
import cv2
import numpy as np
import uvicorn
from typing import Any

# IMPORT THE ENGINE
from Engines.ocr_engine import CardScannerEngine

# Global variable to hold the engine instance
scanner: CardScannerEngine = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Load the heavy models ONCE on startup
    global scanner
    scanner = CardScannerEngine(ollama_model="llama3")
    yield
    print("Shutting down engine...")


app = FastAPI(lifespan=lifespan)


@app.get("/")
def home():
    return {"message": "Ollama OCR API is Running."}


@app.post("/scan", tags=["AI Scanner"])
async def scan_card(file: UploadFile = File(...)):
    # 1. Read Image
    if file.content_type not in ["image/jpeg", "image/png"]:
        raise HTTPException(400, "Invalid file type")

    contents = await file.read()
    nparr = np.frombuffer(contents, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    # 2. Use the imported Engine
    # This runs YOLO -> EasyOCR -> Ollama
    result_data = scanner.process_image_full(img)

    return {
        "success": True,
        "data": result_data
    }


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)