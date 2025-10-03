from django.contrib import admin
from .models import Prediction

@admin.register(Prediction)
class PredictionAdmin(admin.ModelAdmin):
    list_display = ('total_bill', 'sex', 'smoker', 'day', 'time', 'size', 'predicted_tip', 'created_at')
    list_filter = ('day', 'time', 'sex', 'smoker')
    search_fields = ('total_bill', 'predicted_tip')
