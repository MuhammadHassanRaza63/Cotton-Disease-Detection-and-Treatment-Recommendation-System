"""
Django Management Command to Train Cotton Disease Classifier
Usage: python manage.py train_model
"""

from django.core.management.base import BaseCommand
from django.conf import settings
import os
import sys

# Add project root to path
sys.path.insert(0, os.path.dirname(settings.BASE_DIR))

from ml_model import main as train_main


class Command(BaseCommand):
    help = 'Train the Cotton Disease Classification Model'

    def add_arguments(self, parser):
        parser.add_argument(
            '--samples',
            type=int,
            default=100,
            help='Number of training samples per disease class'
        )
        parser.add_argument(
            '--epochs',
            type=int,
            default=50,
            help='Number of training epochs'
        )
        parser.add_argument(
            '--batch-size',
            type=int,
            default=32,
            help='Batch size for training'
        )

    def handle(self, *args, **options):
        self.stdout.write(
            self.style.SUCCESS('🌾 Starting Cotton Disease Model Training...')
        )
        
        try:
            # Run training pipeline
            train_main()
            
            self.stdout.write(
                self.style.SUCCESS('✅ Model training completed successfully!')
            )
            self.stdout.write(
                self.style.SUCCESS('📍 Model saved at: detection/models/cotton_disease_classifier.h5')
            )
            
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'❌ Model training failed: {str(e)}')
            )
            sys.exit(1)
