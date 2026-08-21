from flask import Flask, request, render_template
from ultralytics import YOLO
import cv2
import os

app = Flask(__name__)
model = YOLO("runs/detect/train-9/weights/best.pt")

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    result_image = None

    if request.method == "POST":
        file = request.files["image"]
        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)

        results = model(filepath)
        annotated = results[0].plot()

        result_filename = "result_" + file.filename
        result_path = os.path.join(UPLOAD_FOLDER, result_filename)
        cv2.imwrite(result_path, annotated)

        result_image = result_filename

    return render_template("index.html", result_image=result_image)

if __name__ == "__main__":
    app.run(debug=True)