from ultralytics import YOLO

model = YOLO("runs/detect/train-8/weights/best.pt")
model.export(format="onnx")