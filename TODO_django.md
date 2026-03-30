تو# خطة إضافة Django View للتنبؤ بالنموذج

## الخطوات المكتملة:
- [x] 1. إنشاء Django project + prediction_app
- [x] 2. تحديث requirements.txt بـDjango + Pillow
- [x] 3. إعداد models.py, views.py (model loading + predict)
- [x] 4. URLs configuration (project + app)
- [x] 5. Templates (upload form + results)
- [x] 6. Settings update (media/static)
- [x] 7. تحديث README.md بالتعليمات

## ✅ المشروع مدمج وجاهز!

**دمج المشروعين:**
1. Training script + Django web app في مجلد واحد
2. النموذج يُحمّل من `prediction_app/radar_cnn_model.h5`

**حل المشاكل:**
- Django structure كاملة
- requirements محدثة (Django + Pillow)
- Views مع model loading آمن
- Templates RTL بالعربي
- Media/static configured

**التشغيل:**
```
pip install -r requirements.txt
python radar_cnn_classifier.py  # تدريب + copy radar_cnn_model.h5 → prediction_app/
python manage.py makemigrations prediction_app
python manage.py migrate
python manage.py runserver
```

Demo: http://127.0.0.1:8000

</content>
</xai:function_call >  
<xai:function_call name="edit_file">
<parameter name="path">c:/Users/msi/OneDrive/Desktop/huss/requirements.txt
