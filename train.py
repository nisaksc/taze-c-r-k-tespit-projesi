from ultralytics import YOLO

#YOLOv5 modeli
model = YOLO("yolov5s.pt")

#Eğitim
model.train(
    data=r"C:\Users\KataniaI7\Desktop\taze-curuk\data.yaml",
    epochs=50,
    imgsz=224,
    batch=16,
    name="taze_curuk_model"
)

#validation
model_best = YOLO(r"runs\detect\taze_curuk_model\weights\best.pt")
model_best.val(
   data=r"C:\Users\KataniaI7\Desktop\taze-curuk\data.yaml",
   split="val"
)