from ultralytics import YOLO

# modeli yükle
model = YOLO("runs/detect/train/weights/best.pt")

# tahmin yapılacak resim
results = model("normalres.jpg", show=True)