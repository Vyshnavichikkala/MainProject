from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone

class Symptom(models.Model):
    name = models.CharField(max_length=255, unique=True)
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.name

class Disease(models.Model):
    name = models.CharField(max_length=255, unique=True)
    description = models.TextField(blank=True)
    precautions = models.TextField(blank=True)

    def __str__(self):
        return self.name

class DiseaseSymptomMap(models.Model):
    disease = models.ForeignKey(Disease, on_delete=models.CASCADE)
    symptom = models.ForeignKey(Symptom, on_delete=models.CASCADE)
    weight = models.FloatField(default=1.0)

    def __str__(self):
        return f"{self.disease.name} - {self.symptom.name}"

class Prediction(models.Model):
    # User is now a required field. A prediction cannot exist without a user.
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE)
    input_symptoms = models.JSONField()
    prediction_result = models.JSONField()
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Prediction for {self.user.username} at {self.created_at}"