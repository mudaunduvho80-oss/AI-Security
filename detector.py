
from pathlib import Path
from ultralytics import YOLO
from config import CONFIDENCE_THRESHOLD, PERSON_CLASS

# Locate the model file
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "yolo26n.pt"

# Load the YOLO model
model = YOLO(str(MODEL_PATH))


def detect_person(frame):

    results = model(
        frame,
        conf=CONFIDENCE_THRESHOLD,
        verbose=False
    )

    person_detected = False

    for result in results:

        for box in result.boxes:

            class_id = int(box.cls[0])
            class_name = model.names[class_id]

            if class_name == PERSON_CLASS:
                person_detected = True

    return person_detected, results
