"""
🌾 Django Integration for Cotton Disease ML Model
Handles model loading and prediction in Django views
"""

import os
import numpy as np
import tensorflow as tf
from PIL import Image
from io import BytesIO
import json

# Model configuration
MODEL_DIR = os.path.join(os.path.dirname(__file__), 'models')
MODEL_PATH = os.path.join(MODEL_DIR, 'cotton_disease_classifier.h5')
CLASS_MAPPING_PATH = os.path.join(MODEL_DIR, 'class_mapping.json')

# Global model variable
_model = None
_class_mapping = None


def get_model():
    """Lazy load model to avoid loading on every request"""
    global _model
    if _model is None:
        if os.path.exists(MODEL_PATH):
            try:
                _model = tf.keras.models.load_model(MODEL_PATH)
                print(f"✅ ML Model loaded from {MODEL_PATH}")
            except Exception as e:
                print(f"❌ Error loading model: {e}")
                return None
        else:
            print(f"⚠️  Model not found at {MODEL_PATH}")
            return None
    return _model


def get_class_mapping():
    """Load disease class mapping"""
    global _class_mapping
    if _class_mapping is None:
        if os.path.exists(CLASS_MAPPING_PATH):
            try:
                with open(CLASS_MAPPING_PATH, 'r') as f:
                    _class_mapping = json.load(f)
                    _class_mapping = {int(k): v for k, v in _class_mapping.items()}
            except Exception as e:
                print(f"❌ Error loading class mapping: {e}")
                return None
        else:
            # Default mapping if file not found
            _class_mapping = {
                0: 'Bacterial Blight',
                1: 'Leaf Spot',
                2: 'Anthracnose',
                3: 'Powdery Mildew',
                4: 'Root Rot',
                5: 'Healthy Plant'
            }
    return _class_mapping


def preprocess_image(image_file, target_size=(224, 224)):
    """
    Preprocess image for model prediction
    
    Args:
        image_file: Django UploadedFile object
        target_size: Target image size for model
    
    Returns:
        Preprocessed image array
    """
    try:
        # Read image from file
        if isinstance(image_file, str):
            img = Image.open(image_file)
        else:
            img = Image.open(BytesIO(image_file.read()))
        
        # Convert to RGB if needed
        if img.mode != 'RGB':
            img = img.convert('RGB')
        
        # Resize to target size
        img = img.resize(target_size, Image.Resampling.LANCZOS)
        
        # Convert to numpy array and normalize
        img_array = np.array(img, dtype=np.float32) / 255.0
        
        # Add batch dimension
        img_array = np.expand_dims(img_array, axis=0)
        
        return img_array, True, None
    
    except Exception as e:
        return None, False, str(e)


def predict_disease(image_file):
    """
    Predict cotton disease from image
    
    Args:
        image_file: Django UploadedFile object
    
    Returns:
        {
            'success': bool,
            'disease': str,
            'confidence': float,
            'disease_ur': str,
            'all_predictions': {disease: confidence},
            'error': str (if success is False)
        }
    """
    # Get model
    model = get_model()
    if model is None:
        return {
            'success': False,
            'error': 'Model not loaded. Please train the model first.',
            'disease': None,
            'confidence': None,
            'disease_ur': None,
            'all_predictions': {}
        }
    
    # Preprocess image
    img_array, success, error = preprocess_image(image_file)
    if not success:
        return {
            'success': False,
            'error': f'Image preprocessing error: {error}',
            'disease': None,
            'confidence': None,
            'disease_ur': None,
            'all_predictions': {}
        }
    
    # Get predictions
    try:
        predictions = model.predict(img_array, verbose=0)[0]
        confidence = float(np.max(predictions))
        predicted_class = int(np.argmax(predictions))
        
        # Get class mapping
        class_mapping = get_class_mapping()
        disease_name = class_mapping.get(predicted_class, 'Unknown')
        
        # Urdu translations
        disease_urdu_map = {
            'Bacterial Blight': 'بیکٹیریل بلائٹ',
            'Leaf Spot': 'پتوں پر داغ',
            'Anthracnose': 'اینتھریکنوز',
            'Powdery Mildew': 'پاؤڈری مولڈ',
            'Root Rot': 'جڑوں کی سڑن',
            'Healthy Plant': 'صحت مند پودہ'
        }
        disease_urdu = disease_urdu_map.get(disease_name, disease_name)
        
        # All predictions with confidence scores
        all_predictions = {}
        for idx, confidence_score in enumerate(predictions):
            disease = class_mapping.get(idx, 'Unknown')
            all_predictions[disease] = float(confidence_score)
        
        return {
            'success': True,
            'disease': disease_name,
            'disease_ur': disease_urdu,
            'confidence': confidence,
            'all_predictions': all_predictions,
            'error': None
        }
    
    except Exception as e:
        return {
            'success': False,
            'error': f'Prediction error: {str(e)}',
            'disease': None,
            'disease_ur': None,
            'confidence': None,
            'all_predictions': {}
        }


def get_model_info():
    """Get information about the model"""
    model = get_model()
    if model is None:
        return {
            'loaded': False,
            'info': 'Model not loaded'
        }
    
    return {
        'loaded': True,
        'input_shape': tuple(model.input_shape),
        'output_shape': tuple(model.output_shape),
        'total_params': model.count_params(),
        'trainable_params': sum([np.prod(w.shape) for w in model.trainable_weights]),
        'non_trainable_params': sum([np.prod(w.shape) for w in model.non_trainable_weights]),
        'classes': get_class_mapping()
    }
