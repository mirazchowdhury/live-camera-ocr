# Live Camera OCR and Business Card Scanner API

A Python based live camera OCR and AI business card extraction project. The system can scan a business card from an uploaded image through a FastAPI endpoint or from a live webcam feed. It uses YOLO for card region detection, EasyOCR for text extraction, and a local Ollama Llama model for converting raw OCR text into structured JSON.

## Project Summary

This repository provides a small AI powered OCR pipeline for business card scanning. The active API is written with FastAPI. It receives an image file, decodes the image with OpenCV, runs a scanner engine, detects the card region, extracts text from the card, sends the extracted text to a local Llama model through Ollama, and returns structured business card information.

The repository also contains a live camera script. The live camera script opens the webcam, searches for a card, draws a detection box, and allows the user to press `s` to scan the current frame.

## Repository Link

```text
https://github.com/mirazchowdhury/live-camera-ocr
```

## Main Features

1. FastAPI based OCR service.
2. Image upload endpoint for card scanning.
3. Live webcam scanner script.
4. YOLO based card or object region detection.
5. EasyOCR based English text extraction.
6. Ollama Llama based information formatting.
7. JSON response generation.
8. Business card field extraction.
9. Local client script for testing the API.
10. OpenCV based image decoding and webcam preview.
11. Model loading during FastAPI startup.
12. Support for JPEG and PNG image uploads.

## Current Repository Structure

```text
live-camera-ocr/
    main.py
    live_cam.py
    client_test.py
    requirements.txt
    yolov8n.pt

    Engines/
        __init__.py
        ocr_engine.py

    __pycache__/
    .idea/
```

## File Details

### main.py

This is the active FastAPI application.

Main responsibilities:

1. Creates the FastAPI app.
2. Uses a lifespan function to load the scanner engine once during startup.
3. Defines a root route.
4. Defines the `/scan` route.
5. Accepts image uploads through `UploadFile`.
6. Allows only JPEG and PNG files.
7. Decodes image bytes into an OpenCV image.
8. Calls the scanner engine.
9. Returns the extracted JSON result.

Active routes:

```text
GET /
POST /scan
```

The API runs with Uvicorn on port `8000`.

### Engines/ocr_engine.py

This file contains the main `CardScannerEngine` class.

The engine performs the following tasks:

1. Loads the YOLO model from `yolov8n.pt`.
2. Loads EasyOCR for English text extraction.
3. Connects to a local Ollama server through an OpenAI compatible client.
4. Detects the best bounding box in an input frame.
5. Crops the detected card area.
6. Reads text from the crop using EasyOCR.
7. Sends raw OCR text to the Llama model.
8. Cleans and parses the JSON response.

Required output fields from the AI parser:

1. `employee_name`
2. `employee_phone`
3. `employee_email`
4. `employee_designation`
5. `company_name`
6. `company_address`

### live_cam.py

This script runs the webcam based scanner.

Main responsibilities:

1. Opens the default webcam using OpenCV.
2. Sets camera resolution to `1280 x 720`.
3. Detects a card or object in the frame.
4. Draws a green detection box.
5. Shows a live window named `Live AI Scanner`.
6. Allows the user to press `s` to scan.
7. Allows the user to press `q` to quit.
8. Prints raw OCR text and final parsed result in the terminal.

### client_test.py

This file tests the API endpoint using the `requests` library.

It sends an image file named `card_test.jpg` to:

```text
http://127.0.0.1:8000/scan
```

Then it prints the returned JSON response.

### requirements.txt

The repository dependency file currently keeps packages in one line.

Current packages:

```text
fastapi uvicorn ultralytics easyocr python-multipart opencv-python-headless numpy pandas opencv-python openai
```

A cleaner format is provided later in this README.

### yolov8n.pt

This is the YOLO model file used by the scanner engine.

## System Workflow

```text
Input image or webcam frame
    YOLO detects candidate card region
        OpenCV crops the detected region
            EasyOCR extracts raw English text
                Ollama Llama model structures the text
                    JSON output is returned
```

## API Workflow

```text
Client sends image file
    FastAPI receives file
        File type is checked
            Image bytes are decoded
                Scanner engine processes image
                    Structured JSON is returned
```

## Live Camera Workflow

```text
Webcam starts
    Frame is captured
        YOLO searches for a card region
            Detection box is drawn
                User presses s
                    OCR and AI parsing run
                        Result is printed
```

## Technology Stack

1. Python.
2. FastAPI.
3. Uvicorn.
4. OpenCV.
5. Ultralytics YOLO.
6. EasyOCR.
7. OpenAI Python client.
8. Ollama.
9. Llama 3.
10. NumPy.
11. Requests for client testing.

## Prerequisites

Before running the project, make sure these are available:

1. Python 3.10 or higher.
2. Webcam for live scanner mode.
3. Local image file for API test mode.
4. Ollama installed on the machine.
5. Llama 3 model pulled through Ollama.
6. YOLO model file `yolov8n.pt` in the project root.
7. Internet connection for first time EasyOCR model download.
8. NVIDIA GPU is recommended because EasyOCR is configured with `gpu=True`.

## Ollama Setup

Install Ollama and pull Llama 3.

```bash
ollama pull llama3
```

Run the model once to make sure it is available.

```bash
ollama run llama3
```

The scanner connects to this local server:

```text
http://localhost:11434/v1
```

## Installation

Clone the repository.

```bash
git clone https://github.com/mirazchowdhury/live-camera-ocr.git
cd live-camera-ocr
```

Create a virtual environment.

```bash
python -m venv .venv
```

Activate the virtual environment on Windows.

```bash
.venv\Scripts\activate
```

Activate the virtual environment on Linux or macOS.

```bash
source .venv/bin/activate
```

Upgrade pip.

```bash
python -m pip install --upgrade pip
```

Install project dependencies.

```bash
pip install -r requirements.txt
```

## Clean Requirements Format

If dependency installation fails because the packages are written in one line, rewrite `requirements.txt` like this:

```text
fastapi
uvicorn
ultralytics
easyocr
python-multipart
opencv-python-headless
numpy
pandas
opencv-python
openai
requests
```

For local desktop webcam preview, `opencv-python` is useful. For server only API deployment, `opencv-python-headless` is often enough. Avoid installing both in production unless needed.

## How to Run the API

Run the FastAPI application.

```bash
python main.py
```

Alternative command:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

The API will run at:

```text
http://127.0.0.1:8000
```

Interactive API documentation will be available at:

```text
http://127.0.0.1:8000/docs
```

Alternative documentation page:

```text
http://127.0.0.1:8000/redoc
```

## API Endpoints

### Root Endpoint

```text
GET /
```

Purpose:

Checks whether the OCR API is running.

Response example:

```json
{
    "message": "Ollama OCR API is Running."
}
```

### Scan Card Endpoint

```text
POST /scan
```

Purpose:

Uploads a business card image and returns extracted information.

Accepted file types:

1. `image/jpeg`
2. `image/png`

Request type:

```text
multipart form data
```

Required field name:

```text
file
```

Response example:

```json
{
    "success": true,
    "data": {
        "employee_name": "John Doe",
        "employee_phone": "01700000000",
        "employee_email": "john@example.com",
        "employee_designation": "Manager",
        "company_name": "Example Company",
        "company_address": "Example Address"
    }
}
```

Error response example:

```json
{
    "detail": "Invalid file type"
}
```

## Test the API With curl

```bash
curl -X POST "http://127.0.0.1:8000/scan" -F "file=@card_test.jpg"
```

Replace `card_test.jpg` with your own card image path.

## Test the API With Python

Run the included client script after starting the API.

```bash
python client_test.py
```

The script sends `card_test.jpg` to the API and prints the response.

You can also test manually:

```python
import requests

url = "http://127.0.0.1:8000/scan"
image_path = "card_test.jpg"

with open(image_path, "rb") as image_file:
    response = requests.post(url, files={"file": image_file})

print(response.json())
```

## How to Run the Live Camera Scanner

Start the webcam scanner.

```bash
python live_cam.py
```

Controls:

1. Press `s` to scan the card in view.
2. Press `q` to quit the camera window.

Expected behavior:

1. The webcam opens.
2. A window named `Live AI Scanner` appears.
3. If the system detects a card region, it draws a green box.
4. When `s` is pressed, OCR and Llama parsing are executed.
5. Raw OCR text and final JSON data are printed in the terminal.

## OCR Output Fields

The Llama parser is instructed to return only JSON with these fields:

```json
{
    "employee_name": null,
    "employee_phone": null,
    "employee_email": null,
    "employee_designation": null,
    "company_name": null,
    "company_address": null
}
```

If a field is missing, the parser should return `null`.

## Detection Logic

The current detector uses a general YOLO model.

Key behavior:

1. It runs YOLO on the full frame.
2. It accepts detections with confidence above `0.1`.
3. It selects the highest confidence bounding box.
4. It crops that region with a small margin.
5. It sends the crop to EasyOCR.

Important note:

The current model is `yolov8n.pt`, which is a general object detection model. It is not a custom trained business card detector. For better card detection, train a custom card detection model or replace the logic with contour based card detection.

## OCR Logic

EasyOCR is loaded with English language support.

```python
easyocr.Reader(['en'], gpu=True)
```

If you do not have an NVIDIA GPU, change it to:

```python
easyocr.Reader(['en'], gpu=False)
```

This makes the project run on CPU, but OCR may be slower.

## LLM Parsing Logic

The parser sends the OCR text to a local Llama model through Ollama.

The system prompt instructs the model to:

1. Act as a strict data extraction machine.
2. Read unstructured OCR text from a business card.
3. Return valid JSON only.
4. Fill missing fields with null.
5. Avoid Markdown formatting.
6. Avoid explanatory text.

The model response is parsed with a helper function that tries direct JSON parsing first. If direct parsing fails, it extracts text between the first `{` and the last `}`.

## Current Code Formatting Note

Several files appear to be stored as compressed single line Python code. Python normally requires proper line breaks and indentation. If the code does not run after cloning, reformat these files into standard Python style:

1. `main.py`
2. `live_cam.py`
3. `client_test.py`
4. `Engines/ocr_engine.py`

## Common Errors and Fixes

### Ollama connection error

Cause:

Ollama is not running.

Fix:

Run:

```bash
ollama run llama3
```

Then restart the API.

### Invalid file type

Cause:

The uploaded file is not JPEG or PNG.

Fix:

Upload a `.jpg`, `.jpeg`, or `.png` image.

### No text detected

Cause:

EasyOCR cannot read text from the detected crop.

Fix:

Use a clearer card image, better lighting, and make sure the card fills a large part of the frame.

### Wrong crop selected

Cause:

The general YOLO model detects another object instead of the card.

Fix:

Use a custom business card detector or disable YOLO and pass the full image to OCR.

### EasyOCR GPU error

Cause:

EasyOCR is configured with `gpu=True`, but no compatible GPU is available.

Fix:

Change GPU mode to false in `Engines/ocr_engine.py`.

```python
self.reader = easyocr.Reader(['en'], gpu=False)
```

### Module not found error

Cause:

Dependencies are not installed or the virtual environment is not activated.

Fix:

Activate the environment and reinstall dependencies.

```bash
pip install -r requirements.txt
```

### API returns JSON parsing failed

Cause:

The Llama model returned text that could not be parsed as JSON.

Fix:

Keep temperature low, improve OCR input quality, and make the system prompt stricter.

## Suggested Improvements

1. Reformat all Python source files.
2. Add a proper `README.md`.
3. Add `.gitignore` to exclude cache and IDE files.
4. Remove `__pycache__` from version control.
5. Add `.env` support for model name and Ollama URL.
6. Add a custom business card detection model.
7. Add contour based card crop as a fallback.
8. Add Bangla OCR support if local business cards contain Bangla.
9. Add image preprocessing before EasyOCR.
10. Add uploaded image size validation.
11. Add better exception handling for corrupt images.
12. Add API response schemas with Pydantic.
13. Add unit tests for JSON parsing.
14. Add sample card image for demo testing.
15. Add Docker support.
16. Add CPU and GPU setup instructions.
17. Add confidence scores from OCR.
18. Add field validation for phone and email.
19. Add logging for detection time, OCR time, and LLM time.
20. Add support for scanning multiple cards in one image.

## Recommended Project Structure

```text
live-camera-ocr/
    app/
        api/
            routes.py
        core/
            config.py
        services/
            scanner_service.py
            ocr_service.py
            llm_service.py
        schemas/
            card_schema.py

    Engines/
        ocr_engine.py

    samples/
        card_test.jpg

    tests/
    requirements.txt
    README.md
```

## Suggested .gitignore

```text
.venv/
__pycache__/
*.pyc
.idea/
.env
*.log
uploads/
outputs/
```

## Production Notes

For production use:

1. Use a production server setup.
2. Add authentication to the API.
3. Limit upload file size.
4. Validate image type and image size.
5. Store no private card images unless required.
6. Keep logs free from private phone numbers and email addresses.
7. Use environment variables for model configuration.
8. Use a stronger document detection model.
9. Add monitoring for OCR and LLM latency.
10. Add a fallback parser when Ollama is unavailable.

## Limitations

1. The detector uses a general YOLO model, not a dedicated card detector.
2. The code is currently formatted as compressed single line Python in some files.
3. EasyOCR is configured for English only.
4. EasyOCR uses GPU mode by default.
5. The API accepts only JPEG and PNG files.
6. There is no authentication layer.
7. There is no Dockerfile.
8. No automated tests are included.
9. No license file is visible in the repository.
10. Results depend strongly on card image quality and OCR clarity.

## License

No license file was visible in the repository when this README was prepared. Add a license before public reuse or commercial use.

## Author

Miraz Uddin Chowdhury

Repository:

```text
https://github.com/mirazchowdhury/live-camera-ocr
```
