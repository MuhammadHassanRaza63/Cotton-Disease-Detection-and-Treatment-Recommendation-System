from django.db import models

class DiseaseType(models.Model):
    """Model for cotton disease types"""
    # English fields
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    symptoms = models.TextField()
    
    # Urdu fields
    name_ur = models.CharField(max_length=100, blank=True, null=True)
    description_ur = models.TextField(blank=True, null=True)
    symptoms_ur = models.TextField(blank=True, null=True)
    
    severity_level = models.IntegerField(choices=[(1, 'Low'), (2, 'Medium'), (3, 'High')], default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name_plural = "Disease Types"
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Treatment(models.Model):
    """Model for treatment recommendations"""
    disease = models.ForeignKey(DiseaseType, on_delete=models.CASCADE, related_name='treatments')
    
    # English fields
    treatment_name = models.CharField(max_length=200)
    description = models.TextField()
    pesticide_name = models.CharField(max_length=100, blank=True)
    dosage = models.CharField(max_length=100)
    application_method = models.CharField(max_length=200)
    
    # Urdu fields
    treatment_name_ur = models.CharField(max_length=200, blank=True, null=True)
    description_ur = models.TextField(blank=True, null=True)
    pesticide_name_ur = models.CharField(max_length=100, blank=True, null=True)
    dosage_ur = models.CharField(max_length=100, blank=True, null=True)
    application_method_ur = models.CharField(max_length=200, blank=True, null=True)
    
    duration_days = models.IntegerField()
    effectiveness = models.IntegerField(choices=[(1, 'Low'), (2, 'Medium'), (3, 'High')], default=2)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-effectiveness', 'disease']
    
    def __str__(self):
        return f"{self.treatment_name} - {self.disease.name}"


class Detection(models.Model):
    """Model to store detection history"""
    image = models.ImageField(upload_to='uploads/%Y/%m/%d/')
    detected_disease = models.ForeignKey(DiseaseType, on_delete=models.SET_NULL, null=True, blank=True)
    confidence_score = models.FloatField(default=0.0)
    treatments = models.ManyToManyField(Treatment, related_name='detections')
    detection_date = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-detection_date']
    
    def __str__(self):
        return f"Detection - {self.detected_disease} ({self.confidence_score}%)"
