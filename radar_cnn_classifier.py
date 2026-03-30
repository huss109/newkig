import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.layers import Dense, GlobalAveragePooling2D, Dropout
from tensorflow.keras.models import Model
from tensorflow.keras.optimizers import Adam
import matplotlib.pyplot as plt
import numpy as np
import os

# الإعدادات
IMG_SIZE = (224, 224)
BATCH_SIZE = 32
NUM_CLASSES = 6
EPOCHS = 20

# فئات التصنيف
CLASS_NAMES = ['walking', 'running', 'sitting', 'falling', 'waving', 'clapping']

# مسارات البيانات (عدّل حسب موقع dataset الخاص بك)
train_dir = 'dataset/train'
val_dir = 'dataset/val'

# التحقق من وجود المجلدات
if not os.path.exists(train_dir):
    print(f"تحذير: مجلد التدريب غير موجود: {train_dir}")
    print("أنشئ dataset/train/[class_name]/ وأضف الصور.")
if not os.path.exists(val_dir):
    print(f"تحذير: مجلد التحقق غير موجود: {val_dir}")
    print("أنشئ dataset/val/[class_name]/ وأضف الصور.")

# Data Augmentation و Preprocessing
train_datagen = ImageDataGenerator(
    rescale=1./255,
    rotation_range=20,
    width_shift_range=0.2,
    height_shift_range=0.2,
    horizontal_flip=True,
    shear_range=0.2,
    zoom_range=0.2,
    fill_mode='nearest'
)

val_datagen = ImageDataGenerator(rescale=1./255)

# تحميل البيانات
train_generator = train_datagen.flow_from_directory(
    train_dir,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    classes=CLASS_NAMES
)

val_generator = val_datagen.flow_from_directory(
    val_dir,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    classes=CLASS_NAMES
)

# بناء النموذج باستخدام Transfer Learning (MobileNetV2)
base_model = MobileNetV2(
    weights='imagenet',
    include_top=False,
    input_shape=(*IMG_SIZE, 3)
)

# تجميد الطبقات الأساسية
base_model.trainable = False

# إضافة الطبقات العلوية
x = base_model.output
x = GlobalAveragePooling2D()(x)
x = Dense(128, activation='relu')(x)
x = Dropout(0.5)(x)
predictions = Dense(NUM_CLASSES, activation='softmax')(x)

model = Model(inputs=base_model.input, outputs=predictions)

# تجميع النموذج
model.compile(
    optimizer=Adam(learning_rate=0.001),
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

print("ملخص النموذج:")
model.summary()

# تدريب النموذج
history = model.fit(
    train_generator,
    steps_per_epoch=train_generator.samples // BATCH_SIZE,
    epochs=EPOCHS,
    validation_data=val_generator,
    validation_steps=val_generator.samples // BATCH_SIZE
)

# حفظ النموذج
model.save('radar_cnn_model.h5')
print("تم حفظ النموذج في radar_cnn_model.h5")

# رسم تاريخ التدريب
plt.figure(figsize=(12, 4))

plt.subplot(1, 2, 1)
plt.plot(history.history['accuracy'], label='دقة التدريب')
plt.plot(history.history['val_accuracy'], label='دقة التحقق')
plt.title('دقة النموذج')
plt.xlabel('Epoch')
plt.ylabel('Accuracy')
plt.legend()

plt.subplot(1, 2, 2)
plt.plot(history.history['loss'], label='خسارة التدريب')
plt.plot(history.history['val_loss'], label='خسارة التحقق')
plt.title('خسارة النموذج')
plt.xlabel('Epoch')
plt.ylabel('Loss')
plt.legend()

plt.savefig('training_history.png')
plt.show()

print("تم حفظ الرسم البياني في training_history.png")
print("اكتمل التنفيذ بنجاح!")

