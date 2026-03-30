from django.db import models

# No database models needed for prediction

class PredictionRecord(models.Model):
    """Optional: سجل التنبؤات للتخزين"""
    image = models.ImageField(upload_to='predictions/')
    predicted_class = models.CharField(max_length=50)
    confidence = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.predicted_class} ({self.confidence:.2f})"

