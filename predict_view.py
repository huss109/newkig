from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from PIL import Image
import numpy as np
import tensorflow as tf
import os

# الإعدادات
CLASS_NAMES = ['Walking', 'Running', 'Sitting', 'Falling', 'Waving', 'Clapping']
IMG_SIZE = (224, 224)
MODEL_PATH = 'radar_cnn_model.h5'  # ضع النموذج هنا

# تحميل النموذج
model = None
if os.path.exists(MODEL_PATH):
    model = tf.keras.models.load_model(MODEL_PATH)
else:
    print("⚠️ النموذج غير موجود")

def preprocess_image(image):
    """معالجة الصورة للنموذج"""
    image = image.resize(IMG_SIZE)
    image = np.array(image, dtype=np.float32) / 255.0
    image = np.expand_dims(image, axis=0)
    return image

@csrf_exempt
@require_http_methods(["POST"])
def predict_activity(request):
    """
    Django view للتنبؤ بالنشاط من صورة radar spectrogram
    
    POST parameters:
    - image: file upload
    
    Returns:
    JSON with predicted_class, confidence, all_predictions
    """
    if 'image' not in request.FILES:
        return JsonResponse({
            'error': 'يجب تحميل صورة'
        }, status=400)
    
    # قراءة الصورة
    image_file = request.FILES['image']
    image = Image.open(image_file).convert('RGB')
    
    if model is None:
        return JsonResponse({
            'error': 'النموذج غير محمل',
            'model_path': MODEL_PATH
        }, status=500)
    
    # المعالجة والتنبؤ
    processed_image = preprocess_image(image)
    predictions = model.predict(processed_image, verbose=0)[0]
    
    # النتيجة الأفضل
    predicted_idx = np.argmax(predictions)
    predicted_class = CLASS_NAMES[predicted_idx]
    confidence = float(predictions[predicted_idx])
    
    # جميع التنبؤات
    all_predictions = [
        {
            'class': CLASS_NAMES[i],
            'confidence': float(predictions[i])
        }
        for i in range(len(CLASS_NAMES))
    ]
    
    return JsonResponse({
        'success': True,
        'predicted_class': predicted_class,
        'confidence': confidence,
        'confidence_percent': f"{confidence*100:.1f}%",
        'all_predictions': all_predictions
    })

# مثال الاستخدام في urls.py:
# path('predict/', predict_activity, name='predict_activity')

