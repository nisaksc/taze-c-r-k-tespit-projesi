# Meyve Tazelik Tespiti

Bu proje, yapay zeka kullanılarak meyvelerin *taze* veya *çürük* olduğunu tespit etmek için hazırlanmıştır.

## Proje
Bu proje, ders kapsamında YOLOv8 modeli kullanılarak geliştirilmiştir.  
Model, meyve görselleri üzerinde eğitilmiş ve iki sınıf üzerinden tahmin yapmaktadır:

- taze
- çürük

## Sonuçlar
| Metrik | Değer |
|--------|-------|
| mAP50 | %85 |
| Hassasiyet | %84 |
| Hatırlatma | %83 |

## Veri Seti
- 2 sınıf: taze ve çürük
- Yaklaşık 2000 görsel
- Etiketleme: Roboflow
- Veri artırma: augment işlemleri uygulanmıştır

## Kullanılan Teknolojiler
- Python 3.10
- YOLOv8
- OpenCV
- Roboflow
- Anaconda

## Kurulum
```bash
conda create -n yolo_env python=3.10 -y
conda activate yolo_env
pip install ultralytics
pip install opencv-python

## Model Eğitimi
Python train.py

## Tahmin
Python grslcikti.py

## Dosya yapısı
meyve-tespit-projesi/
├── train.py
├── grslcikti.py
└── README.md

##Eğitim Parametreleri
•Model: YOLOv8s
•Epoch: 50
•Görüntü boyutu: 224x224
•Batch size: 16
•Optimizer: AdamW