from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from django.shortcuts import render
from .models import DiseaseType, Treatment, Detection
from .serializers import DiseaseTypeSerializer, TreatmentSerializer, DetectionSerializer, DetectionCreateSerializer
import random


class DiseaseTypeViewSet(viewsets.ModelViewSet):
    """ViewSet for DiseaseType model"""
    queryset = DiseaseType.objects.all()
    serializer_class = DiseaseTypeSerializer
    
    @action(detail=False, methods=['get'])
    def list_all(self, request):
        """List all diseases"""
        diseases = DiseaseType.objects.all()
        serializer = self.get_serializer(diseases, many=True)
        return Response(serializer.data)


class TreatmentViewSet(viewsets.ModelViewSet):
    """ViewSet for Treatment model"""
    queryset = Treatment.objects.all()
    serializer_class = TreatmentSerializer
    
    @action(detail=False, methods=['get'])
    def by_disease(self, request):
        """Get treatments by disease ID"""
        disease_id = request.query_params.get('disease_id')
        if disease_id:
            treatments = Treatment.objects.filter(disease_id=disease_id)
            serializer = self.get_serializer(treatments, many=True)
            return Response(serializer.data)
        return Response({'error': 'disease_id parameter required'}, status=status.HTTP_400_BAD_REQUEST)


class DetectionViewSet(viewsets.ModelViewSet):
    """ViewSet for Detection model"""
    queryset = Detection.objects.all()
    serializer_class = DetectionSerializer
    parser_classes = (MultiPartParser, FormParser)
    
    def get_serializer_class(self):
        if self.action == 'create':
            return DetectionCreateSerializer
        return DetectionSerializer
    
    @action(detail=False, methods=['post'])
    def detect_disease(self, request):
        """Detect disease from uploaded image"""
        serializer = DetectionCreateSerializer(data=request.data)
        if serializer.is_valid():
            detection = serializer.save()
            
            # Simulate disease detection (replace with actual ML model)
            diseases = DiseaseType.objects.all()
            if diseases.exists():
                detected_disease = random.choice(diseases)
                confidence = round(random.uniform(0.7, 0.99), 2)
                
                detection.detected_disease = detected_disease
                detection.confidence_score = confidence
                detection.save()
                
                # Add recommended treatments
                treatments = detected_disease.treatments.all()
                detection.treatments.set(treatments)
                
                response_serializer = DetectionSerializer(detection)
                return Response(response_serializer.data, status=status.HTTP_201_CREATED)
            
            return Response({'error': 'No diseases available'}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['get'])
    def history(self, request):
        """Get detection history"""
        detections = Detection.objects.all()[:10]  # Last 10 detections
        serializer = DetectionSerializer(detections, many=True)
        return Response(serializer.data)


def index(request):
    """Main page view"""
    return render(request, 'index.html')


def results(request):
    """Results page view"""
    return render(request, 'results.html')
