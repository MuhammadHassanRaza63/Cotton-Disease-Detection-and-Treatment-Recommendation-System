from rest_framework import serializers
from .models import DiseaseType, Treatment, Detection


class TreatmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Treatment
        fields = ['id', 'treatment_name', 'treatment_name_ur', 'description', 'description_ur', 
                  'pesticide_name', 'pesticide_name_ur', 'dosage', 'dosage_ur',
                  'application_method', 'application_method_ur', 'duration_days', 'effectiveness']


class DiseaseTypeSerializer(serializers.ModelSerializer):
    treatments = TreatmentSerializer(many=True, read_only=True)
    
    class Meta:
        model = DiseaseType
        fields = ['id', 'name', 'name_ur', 'description', 'description_ur', 
                  'symptoms', 'symptoms_ur', 'severity_level', 'treatments']


class DetectionSerializer(serializers.ModelSerializer):
    detected_disease = DiseaseTypeSerializer(read_only=True)
    treatments = TreatmentSerializer(many=True, read_only=True)
    
    class Meta:
        model = Detection
        fields = ['id', 'image', 'detected_disease', 'confidence_score', 'treatments', 'detection_date']


class DetectionCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Detection
        fields = ['image']
