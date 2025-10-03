from django.db import models

class Prediction(models.Model):
    total_bill = models.FloatField()
    sex = models.CharField(max_length=10)
    smoker = models.CharField(max_length=5)
    day = models.CharField(max_length=10)
    time = models.CharField(max_length=10)
    size = models.IntegerField()
    predicted_tip = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Prediction for ${self.total_bill} bill - Tip: ${self.predicted_tip}"
