
from flask import Flask, render_template, Response
import cv2
import numpy as np
from detector import detect_person
from alert import send_alert

app = Flask(__name__)

person_was_detected = False


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/detect", methods=["POST"])
def detect():
    global person_was_detected

    from flask import request

    file = request.files.get("frame")

    if file is None:
        return {"error": "No camera frame received"}, 400

    image_bytes = np.frombuffer(file.read(), np.uint8)
    frame = cv2.imdecode(image_bytes, cv2.IMREAD_COLOR)

    if frame is None:
        return {"error": "Invalid image"}, 400

    try:
    person_detected, results = detect_person(frame)

except Exception as error:
    import traceback
    traceback.print_exc()

    return {
        "error": str(error)
    }, 500

    if person_detected and not person_was_detected:
        send_alert()

    if not person_detected and person_was_detected:
        print("PERSON LEFT!")

    person_was_detected = person_detected

    annotated_frame = results[0].plot()

    success, encoded_frame = cv2.imencode(".jpg", annotated_frame)

    if not success:
        return {"error": "Could not process frame"}, 500

    return Response(
        encoded_frame.tobytes(),
        mimetype="image/jpeg"
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
