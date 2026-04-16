from django.contrib import admin
from .models import DiseaseType, Treatment, Detection


@admin.register(DiseaseType)
class DiseaseTypeAdmin(admin.ModelAdmin):
    list_display = ['name', 'name_ur', 'severity_level', 'created_at']
    search_fields = ['name', 'name_ur', 'description', 'description_ur']
    list_filter = ['severity_level', 'created_at']
    fieldsets = (
        ('English', {
            'fields': ('name', 'description', 'symptoms')
        }),
        ('اردو', {
            'fields': ('name_ur', 'description_ur', 'symptoms_ur')
        }),
        ('Settings', {
            'fields': ('severity_level',)
        }),
    )


@admin.register(Treatment)
class TreatmentAdmin(admin.ModelAdmin):
    list_display = ['treatment_name', 'treatment_name_ur', 'disease', 'effectiveness', 'created_at']
    search_fields = ['treatment_name', 'treatment_name_ur', 'pesticide_name', 'pesticide_name_ur']
    list_filter = ['disease', 'effectiveness', 'created_at']
    fieldsets = (
        ('Disease', {
            'fields': ('disease',)
        }),
        ('English', {
            'fields': ('treatment_name', 'description', 'pesticide_name', 'dosage', 'application_method')
        }),
        ('اردو', {
            'fields': ('treatment_name_ur', 'description_ur', 'pesticide_name_ur', 'dosage_ur', 'application_method_ur')
        }),
        ('Settings', {
            'fields': ('duration_days', 'effectiveness')
        }),
    )


@admin.register(Detection)
class DetectionAdmin(admin.ModelAdmin):
    list_display = ['detected_disease', 'confidence_score', 'detection_date']
    search_fields = ['detected_disease__name']
    list_filter = ['detected_disease', 'confidence_score', 'detection_date']
    readonly_fields = ['detection_date', 'image']
