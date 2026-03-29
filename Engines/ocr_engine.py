import cv2
import easyocr
import json
import re
from ultralytics import YOLO
from openai import OpenAI


class CardScannerEngine:
    def __init__(self, ollama_model="llama3"):
        print("--- INITIALIZING ENGINE ---")
        print(f"Loading YOLOv8...")
        self.yolo = YOLO('yolov8n.pt')

        print(f"Loading EasyOCR...")
        self.reader = easyocr.Reader(['en'], gpu=True)  # Set gpu=False if no Nvidia GPU

        print(f"Linking to Ollama ({ollama_model})...")
        self.ollama_client = OpenAI(
            base_url='http://localhost:11434/v1',
            api_key='ollama',
        )
        self.model_name = ollama_model
        print("--- ENGINE READY ---")

    def detect_card(self, frame):
        # Detect any object with low confidence
        results = self.yolo(frame, verbose=False)
        best_box = None
        max_conf = 0.0

        for r in results:
            for box in r.boxes:
                if box.conf[0] > 0.1:  # Low threshold to catch everything
                    if box.conf[0] > max_conf:
                        max_conf = box.conf[0]
                        best_box = box.xyxy[0].cpu().numpy()
        return best_box

    def extract_text(self, image_crop):
        return self.reader.readtext(image_crop, detail=0)

    def clean_and_parse_json(self, ai_response):
        """
        Smart function to find JSON inside AI chatter.
        It looks for the first '{' and the last '}' and ignores everything else.
        """
        try:
            # 1. Try direct parsing
            return json.loads(ai_response)
        except:
            pass

        # 2. Find the curly braces manually
        start_index = ai_response.find('{')
        end_index = ai_response.rfind('}')

        if start_index != -1 and end_index != -1:
            json_str = ai_response[start_index: end_index + 1]
            try:
                return json.loads(json_str)
            except:
                pass

        # 3. Fallback: Return raw text if JSON fails
        return {"error": "JSON Parsing Failed", "raw_ai_response": ai_response}

    def struct_data_with_llm(self, text_list):
        raw_text = "\n".join(text_list)

        system_prompt = """
        You are a strict data extraction machine. 
        Input: Unstructured OCR text from a business card.
        Output: valid JSON only.

        Fields required: 
        - employee_name
        - employee_phone (fix typos like '0l' to '01')
        - employee_email
        - employee_designation
        - company_name
        - company_address

        If a field is missing, use null.
        DO NOT include markdown formatting (like ```json).
        DO NOT say "Here is the output".
        Just output the JSON object.
        """

        try:
            response = self.ollama_client.chat.completions.create(
                model=self.model_name,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": f"Text:\n{raw_text}"}
                ],
                temperature=0.1,  # Zero creativity, strict logic
                response_format={"type": "json_object"}
            )
            ai_content = response.choices[0].message.content
            print(ai_content)

            # Use the new smart cleaner
            return self.clean_and_parse_json(ai_content)

        except Exception as e:
            return {"error": str(e), "raw_text_debug": raw_text}

    def process_image_full(self, image):
        # 1. Detect
        bbox = self.detect_card(image)
        if bbox is None:
            crop = image
        else:
            x1, y1, x2, y2 = map(int, bbox)
            h, w, _ = image.shape
            x1, y1 = max(0, x1 - 10), max(0, y1 - 10)
            x2, y2 = min(w, x2 + 10), min(h, y2 + 10)
            crop = image[y1:y2, x1:x2]

        # 2. OCR
        text_list = self.extract_text(crop)

        # 3. LLM Structure
        if not text_list:
            return {"error": "No text detected"}

        return self.struct_data_with_llm(text_list)