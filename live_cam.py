import cv2
import time
# If you moved ocr_engine.py to the main folder:
from Engines.ocr_engine import CardScannerEngine


# If it is still in the Engines folder, use: from Engines.ocr_engine import CardScannerEngine

def start_camera():
    engine = CardScannerEngine(ollama_model="llama3")

    cap = cv2.VideoCapture(0)
    cap.set(3, 1280)
    cap.set(4, 720)

    print("--- DEBUG MODE: SHOWING ALL DETECTIONS ---")
    print("Press 's' to scan the card.")
    print("Press 'q' to quit.")

    while True:
        ret, frame = cap.read()
        if not ret: break

        # 1. Get the bounding box
        bbox = engine.detect_card(frame)

        display_frame = frame.copy()

        # 2. Draw the box if found
        if bbox is not None:
            x1, y1, x2, y2 = map(int, bbox)

            # Big Green Box
            cv2.rectangle(display_frame, (x1, y1), (x2, y2), (0, 255, 0), 4)

            # Text Label with Background (easier to read)
            label = "CARD DETECTED - PRESS 'S'"
            t_size = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.7, 2)[0]
            cv2.rectangle(display_frame, (x1, y1 - 30), (x1 + t_size[0], y1), (0, 255, 0), -1)
            cv2.putText(display_frame, label, (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 2)
        else:
            # Visual indicator that system is running but sees nothing
            cv2.putText(display_frame, "Searching...", (50, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

        cv2.imshow("Live AI Scanner", display_frame)

        # 3. Handle Key Presses
        key = cv2.waitKey(1) & 0xFF
        if key == ord('s'):
            if bbox is not None:
                print("📸 SNAPSHOT! Analyzing text...")

                # --- ADD THIS DEBUG BLOCK ---
                # Get the raw text list directly to check quality
                raw_text_debug = engine.extract_text(frame)  # or crop
                print(f"\n[DEBUG] Raw OCR Text Sent to AI:\n{raw_text_debug}\n")
                # -----------------------------

                # Run the AI Pipeline
                data = engine.process_image_full(frame)

                print("\n" + "=" * 40)
                print("RESULT:")
                print(data)
                print("=" * 40 + "\n")
            else:
                print("⚠️ No card in view to scan!")

        if key == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    start_camera()