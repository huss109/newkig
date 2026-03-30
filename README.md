# 🚀 Radar Activity Recognition - Complete ML + Django Deployment

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.17-green.svg)](https://tensorflow.org)
[![Django](https://img.shields.io/badge/Django-5.1-orange.svg)](https://djangoproject.com)

## 📋 وصف المشروع
**تصنيف نشاطات الرادار Micro-Doppler Spectrograms باستخدام CNN**
- **6 فئات:** Walking, Running, Sitting, Falling, Waving, Clapping
- **TensorFlow + Keras** مع MobileNetV2 Transfer Learning
- **Django Web App** للتنبؤ الفوري من صورة
- **Google Colab Training** جاهز

## 🛠️ المتطلبات
```
pip install -r requirements.txt
```

## 📁 هيكل البيانات
```
dataset/
├── train/walking/*.png
├── train/running/*.png
├── train/sitting/*.png
├── train/falling/*.png
├── train/waving/*.png
└── train/clapping/*.png
└── val/ (نفس الهيكل)
```

## 🚀 التنصيب والتشغيل الكامل

### **الخيار 1: Local Training**
```
1. git clone / download project
2. pip install -r requirements.txt
3. ضع dataset/ في الجذر
4. python radar_cnn_classifier.py  # ينتج radar_cnn_model.h5
5. cp radar_cnn_model.h5 prediction_app/
6. cd radar_prediction_project
7. python manage.py migrate
8. python manage.py createsuperuser
9. python manage.py runserver
```

### **الخيار 2: Google Colab (Recommended)**
1. افتح `radar_colab_training.ipynb` في Colab
2. Upload `dataset.zip`
3. Run All → Download `radar_model.h5`
4. `cp radar_model.h5 prediction_app/radar_cnn_model.h5`
5. `python manage.py runserver`

### **الخيار 3: Production (Railway/Render)**
```
git push railway main
# Auto-deploy مع railway.toml
```

## 🌐 الاستخدام
```
# Web UI
http://127.0.0.1:8000/

# API
curl -X POST http://127.0.0.1:8000/predict/ \\
  -F "image=@spectrogram.png"
```

**Response:**
```json
{
  "success": true,
  "predicted_class": "Running", 
  "confidence": 0.94,
  "confidence_pct": "94.0%"
}
```

## 👮 Admin Panel
```
http://127.0.0.1:8000/admin/
Username: admin | Password: admin123
```

## 📊 المخرجات
- `radar_cnn_model.h5` (نموذج مدرب)
- `training_history.png` (رسوم الأداء)
- Django Web App + API جاهزة

## 🔗 روابط سريعة
- **Local Training:** `python radar_cnn_classifier.py`
- **Colab Training:** `radar_colab_training.ipynb`
- **Django API:** `/predict/` 
- **Admin:** `/admin/`

## 📧 دعم
- **Issues:** GitHub Issues
- **Demo:** redmi.me/radar-prediction (قريباً)

---
*Built with ❤️ for Radar Activity Recognition*

