from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DiseaseTypeViewSet, TreatmentViewSet, DetectionViewSet, index, results

router = DefaultRouter()
router.register(r'diseases', DiseaseTypeViewSet)
router.register(r'treatments', TreatmentViewSet)
router.register(r'detections', DetectionViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('index/', index, name='index'),
    path('results/', results, name='results'),
]
