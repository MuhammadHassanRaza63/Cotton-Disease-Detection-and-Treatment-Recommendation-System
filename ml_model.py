"""
🌾 Cotton Disease Classification Model
AI-powered model for accurate cotton disease detection with regularization
"""

import os
import json
import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models, optimizers, callbacks
from tensorflow.keras.applications import MobileNetV2, EfficientNetB0
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
import matplotlib.pyplot as plt
from datetime import datetime

# ============================================================================
# CONFIGURATION
# ============================================================================

MODEL_CONFIG = {
    'input_shape': (224, 224, 3),
    'batch_size': 32,
    'epochs': 50,
    'validation_split': 0.2,
    'test_split': 0.1,
    'learning_rate': 0.001,
    'dropout_rate': 0.5,
    'l2_regularization': 0.0001,
    'early_stopping_patience': 10,
    'reduce_lr_patience': 5,
    'model_name': 'cotton_disease_classifier.h5',
    'model_dir': 'models',
}

# Disease classes
DISEASE_CLASSES = [
    'Bacterial Blight',
    'Leaf Spot',
    'Anthracnose',
    'Powdery Mildew',
    'Root Rot',
    'Healthy Plant'
]

# ============================================================================
# HELPER FUNCTIONS FOR DATA HANDLING
# ============================================================================

def create_synthetic_dataset(num_samples_per_class=100):
    """
    Create synthetic dataset for training
    (In production, use real cotton leaf images)
    """
    print("📊 Creating synthetic training dataset...")
    
    X_train = []
    y_train = []
    
    for class_idx, disease in enumerate(DISEASE_CLASSES):
        for _ in range(num_samples_per_class):
            # Generate random images with class-specific patterns
            img = np.random.randint(0, 256, size=(224, 224, 3), dtype=np.uint8)
            
            # Add class-specific features
            if class_idx == 0:  # Bacterial Blight - red spots
                img[50:150, 50:150] = [200, 50, 50]
            elif class_idx == 1:  # Leaf Spot - brown spots
                img[80:120, 80:120] = [139, 69, 19]
            elif class_idx == 2:  # Anthracnose - dark lesions
                img[100:140, 100:140] = [50, 50, 50]
            elif class_idx == 3:  # Powdery Mildew - white coating
                img[60:160, 60:160] = [200, 200, 200]
            elif class_idx == 4:  # Root Rot - dark edges
                img[0:50, :] = [50, 30, 20]
            else:  # Healthy - green
                img[100:200, 100:200] = [100, 180, 100]
            
            X_train.append(img)
            y_train.append(class_idx)
    
    X_train = np.array(X_train, dtype=np.float32) / 255.0
    y_train = np.array(y_train)
    
    print(f"✅ Dataset created: {X_train.shape} samples, {len(DISEASE_CLASSES)} classes")
    return X_train, y_train


def split_dataset(X, y, test_size=0.1, val_size=0.2):
    """Split data into train, validation, and test sets"""
    print("📂 Splitting dataset...")
    
    from sklearn.model_selection import train_test_split
    
    # Split into train + val and test
    X_temp, X_test, y_temp, y_test = train_test_split(
        X, y, test_size=test_size, random_state=42, stratify=y
    )
    
    # Split train + val into train and val
    val_split = val_size / (1 - test_size)
    X_train, X_val, y_train, y_val = train_test_split(
        X_temp, y_temp, test_size=val_split, random_state=42, stratify=y_temp
    )
    
    print(f"  Train: {X_train.shape[0]} | Val: {X_val.shape[0]} | Test: {X_test.shape[0]}")
    return X_train, X_val, X_test, y_train, y_val, y_test


def apply_data_augmentation(X_train, y_train):
    """Apply data augmentation to prevent overfitting"""
    print("🔄 Applying data augmentation...")
    
    datagen = ImageDataGenerator(
        rotation_range=20,
        width_shift_range=0.2,
        height_shift_range=0.2,
        horizontal_flip=True,
        zoom_range=0.2,
        shear_range=0.2,
        fill_mode='nearest'
    )
    
    # Generate augmented data
    augmented_images = []
    augmented_labels = []
    
    for x, y in zip(X_train, y_train):
        augmented_images.append(x)
        augmented_labels.append(y)
        
        # Create 2 augmented versions per image
        for _ in range(2):
            aug_img = datagen.random_transform(x)
            augmented_images.append(aug_img)
            augmented_labels.append(y)
    
    X_train_aug = np.array(augmented_images)
    y_train_aug = np.array(augmented_labels)
    
    print(f"✅ Data augmented: {X_train_aug.shape[0]} samples")
    return X_train_aug, y_train_aug


# ============================================================================
# MODEL ARCHITECTURE
# ============================================================================

def build_transfer_learning_model(num_classes=len(DISEASE_CLASSES)):
    """
    Build Transfer Learning Model using MobileNetV2
    - Lightweight and efficient
    - Pre-trained on ImageNet
    - Good for mobile deployment
    """
    print("🧠 Building Transfer Learning Model (MobileNetV2)...")
    
    # Load pre-trained MobileNetV2
    base_model = MobileNetV2(
        input_shape=MODEL_CONFIG['input_shape'],
        include_top=False,
        weights='imagenet'
    )
    
    # Freeze base model layers (transfer learning)
    base_model.trainable = False
    
    # Build model with custom layers
    model = models.Sequential([
        base_model,
        
        # Global Average Pooling
        layers.GlobalAveragePooling2D(),
        
        # Dense layers with regularization
        layers.Dense(
            512,
            activation='relu',
            kernel_regularizer=tf.keras.regularizers.l2(MODEL_CONFIG['l2_regularization'])
        ),
        layers.BatchNormalization(),
        layers.Dropout(MODEL_CONFIG['dropout_rate']),
        
        layers.Dense(
            256,
            activation='relu',
            kernel_regularizer=tf.keras.regularizers.l2(MODEL_CONFIG['l2_regularization'])
        ),
        layers.BatchNormalization(),
        layers.Dropout(MODEL_CONFIG['dropout_rate']),
        
        layers.Dense(
            128,
            activation='relu',
            kernel_regularizer=tf.keras.regularizers.l2(MODEL_CONFIG['l2_regularization'])
        ),
        layers.BatchNormalization(),
        layers.Dropout(0.3),
        
        # Output layer
        layers.Dense(num_classes, activation='softmax')
    ])
    
    return model


def build_custom_cnn_model(num_classes=len(DISEASE_CLASSES)):
    """
    Build Custom CNN Model from scratch
    - Lightweight custom architecture
    - Optimized for cotton disease classification
    """
    print("🧠 Building Custom CNN Model...")
    
    model = models.Sequential([
        # Conv Block 1
        layers.Conv2D(32, (3, 3), activation='relu', padding='same',
                     input_shape=MODEL_CONFIG['input_shape'],
                     kernel_regularizer=tf.keras.regularizers.l2(MODEL_CONFIG['l2_regularization'])),
        layers.BatchNormalization(),
        layers.Conv2D(32, (3, 3), activation='relu', padding='same',
                     kernel_regularizer=tf.keras.regularizers.l2(MODEL_CONFIG['l2_regularization'])),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.25),
        
        # Conv Block 2
        layers.Conv2D(64, (3, 3), activation='relu', padding='same',
                     kernel_regularizer=tf.keras.regularizers.l2(MODEL_CONFIG['l2_regularization'])),
        layers.BatchNormalization(),
        layers.Conv2D(64, (3, 3), activation='relu', padding='same',
                     kernel_regularizer=tf.keras.regularizers.l2(MODEL_CONFIG['l2_regularization'])),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.25),
        
        # Conv Block 3
        layers.Conv2D(128, (3, 3), activation='relu', padding='same',
                     kernel_regularizer=tf.keras.regularizers.l2(MODEL_CONFIG['l2_regularization'])),
        layers.BatchNormalization(),
        layers.Conv2D(128, (3, 3), activation='relu', padding='same',
                     kernel_regularizer=tf.keras.regularizers.l2(MODEL_CONFIG['l2_regularization'])),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.25),
        
        # Conv Block 4
        layers.Conv2D(256, (3, 3), activation='relu', padding='same',
                     kernel_regularizer=tf.keras.regularizers.l2(MODEL_CONFIG['l2_regularization'])),
        layers.BatchNormalization(),
        layers.MaxPooling2D((2, 2)),
        layers.Dropout(0.25),
        
        # Dense layers
        layers.Flatten(),
        layers.Dense(512, activation='relu',
                    kernel_regularizer=tf.keras.regularizers.l2(MODEL_CONFIG['l2_regularization'])),
        layers.BatchNormalization(),
        layers.Dropout(MODEL_CONFIG['dropout_rate']),
        
        layers.Dense(256, activation='relu',
                    kernel_regularizer=tf.keras.regularizers.l2(MODEL_CONFIG['l2_regularization'])),
        layers.BatchNormalization(),
        layers.Dropout(0.3),
        
        # Output layer
        layers.Dense(num_classes, activation='softmax')
    ])
    
    return model


# ============================================================================
# TRAINING WITH OPTIMIZATION
# ============================================================================

def get_callbacks():
    """
    Setup callbacks to prevent overfitting and optimize training
    """
    callbacks_list = [
        # Early Stopping - stop if validation loss doesn't improve
        callbacks.EarlyStopping(
            monitor='val_loss',
            patience=MODEL_CONFIG['early_stopping_patience'],
            restore_best_weights=True,
            verbose=1
        ),
        
        # Learning Rate Reduction - reduce LR when stuck
        callbacks.ReduceLROnPlateau(
            monitor='val_loss',
            factor=0.5,
            patience=MODEL_CONFIG['reduce_lr_patience'],
            min_lr=1e-7,
            verbose=1
        ),
        
        # Model Checkpoint - save best model
        callbacks.ModelCheckpoint(
            os.path.join(MODEL_CONFIG['model_dir'], 'best_model.h5'),
            monitor='val_accuracy',
            save_best_only=True,
            verbose=0
        ),
    ]
    
    return callbacks_list


def train_model(X_train, y_train, X_val, y_val, use_transfer_learning=True):
    """
    Train the model with optimization
    """
    print("\n" + "="*70)
    print("🚀 TRAINING COTTON DISEASE CLASSIFIER")
    print("="*70 + "\n")
    
    # Create model directory
    os.makedirs(MODEL_CONFIG['model_dir'], exist_ok=True)
    
    # Build model
    if use_transfer_learning:
        model = build_transfer_learning_model()
    else:
        model = build_custom_cnn_model()
    
    # Compile model with optimizer
    optimizer = optimizers.Adam(learning_rate=MODEL_CONFIG['learning_rate'])
    model.compile(
        optimizer=optimizer,
        loss='sparse_categorical_crossentropy',
        metrics=['accuracy']
    )
    
    print("\n📋 Model Summary:")
    model.summary()
    
    # Get callbacks
    callbacks_list = get_callbacks()
    
    # Train model
    print("\n📚 Starting training...")
    history = model.fit(
        X_train, y_train,
        validation_data=(X_val, y_val),
        epochs=MODEL_CONFIG['epochs'],
        batch_size=MODEL_CONFIG['batch_size'],
        callbacks=callbacks_list,
        verbose=1
    )
    
    return model, history


# ============================================================================
# EVALUATION & METRICS
# ============================================================================

def evaluate_model(model, X_test, y_test, X_val, y_val):
    """
    Comprehensive model evaluation
    """
    print("\n" + "="*70)
    print("📊 MODEL EVALUATION REPORT")
    print("="*70 + "\n")
    
    # Validation metrics
    print("📈 VALIDATION SET:")
    y_val_pred = np.argmax(model.predict(X_val, verbose=0), axis=1)
    val_accuracy = accuracy_score(y_val, y_val_pred)
    val_precision = precision_score(y_val, y_val_pred, average='weighted', zero_division=0)
    val_recall = recall_score(y_val, y_val_pred, average='weighted', zero_division=0)
    val_f1 = f1_score(y_val, y_val_pred, average='weighted', zero_division=0)
    
    print(f"  ✓ Accuracy:  {val_accuracy*100:.2f}%")
    print(f"  ✓ Precision: {val_precision*100:.2f}%")
    print(f"  ✓ Recall:    {val_recall*100:.2f}%")
    print(f"  ✓ F1-Score:  {val_f1*100:.2f}%")
    
    # Test metrics
    print("\n🧪 TEST SET:")
    y_test_pred = np.argmax(model.predict(X_test, verbose=0), axis=1)
    test_accuracy = accuracy_score(y_test, y_test_pred)
    test_precision = precision_score(y_test, y_test_pred, average='weighted', zero_division=0)
    test_recall = recall_score(y_test, y_test_pred, average='weighted', zero_division=0)
    test_f1 = f1_score(y_test, y_test_pred, average='weighted', zero_division=0)
    
    print(f"  ✓ Accuracy:  {test_accuracy*100:.2f}%")
    print(f"  ✓ Precision: {test_precision*100:.2f}%")
    print(f"  ✓ Recall:    {test_recall*100:.2f}%")
    print(f"  ✓ F1-Score:  {test_f1*100:.2f}%")
    
    # Per-class metrics
    print("\n📋 PER-CLASS PERFORMANCE:")
    for idx, disease in enumerate(DISEASE_CLASSES):
        class_mask = y_test == idx
        if class_mask.sum() > 0:
            class_accuracy = accuracy_score(y_test[class_mask], y_test_pred[class_mask])
            print(f"  • {disease:20s}: {class_accuracy*100:6.2f}%")
    
    # Confusion Matrix
    print("\n🔍 CONFUSION MATRIX:")
    cm = confusion_matrix(y_test, y_test_pred)
    print(cm)
    
    return {
        'val_accuracy': val_accuracy,
        'test_accuracy': test_accuracy,
        'val_f1': val_f1,
        'test_f1': test_f1,
        'confusion_matrix': cm.tolist()
    }


def detect_overfitting(history):
    """
    Detect and report overfitting issues
    """
    print("\n" + "="*70)
    print("⚠️  OVERFITTING ANALYSIS")
    print("="*70 + "\n")
    
    train_acc = history.history['accuracy'][-1]
    val_acc = history.history['val_accuracy'][-1]
    accuracy_gap = train_acc - val_acc
    
    train_loss = history.history['loss'][-1]
    val_loss = history.history['val_loss'][-1]
    loss_gap = val_loss - train_loss
    
    print(f"📊 Final Metrics:")
    print(f"  • Training Accuracy:   {train_acc*100:.2f}%")
    print(f"  • Validation Accuracy: {val_acc*100:.2f}%")
    print(f"  • Accuracy Gap:        {accuracy_gap*100:.2f}%")
    print(f"  • Loss Gap:            {loss_gap:.4f}")
    
    # Overfitting detection
    if accuracy_gap > 0.15:
        print("\n⚠️  HIGH OVERFITTING DETECTED!")
        print("  → Increase dropout rate")
        print("  → Add more data augmentation")
        print("  → Increase L2 regularization")
        print("  → Reduce model complexity")
        status = "HIGH"
    elif accuracy_gap > 0.05:
        print("\n⚠️  MODERATE OVERFITTING DETECTED")
        print("  → Consider increasing regularization")
        status = "MODERATE"
    else:
        print("\n✅ GOOD GENERALIZATION - No significant overfitting")
        status = "LOW"
    
    return status


# ============================================================================
# MODEL PERSISTENCE
# ============================================================================

def save_model(model, model_path=None):
    """Save model and metadata"""
    os.makedirs(MODEL_CONFIG['model_dir'], exist_ok=True)
    
    if model_path is None:
        model_path = os.path.join(MODEL_CONFIG['model_dir'], MODEL_CONFIG['model_name'])
    
    model.save(model_path)
    print(f"\n✅ Model saved: {model_path}")
    
    # Save class mapping
    class_mapping = {idx: disease for idx, disease in enumerate(DISEASE_CLASSES)}
    mapping_path = os.path.join(MODEL_CONFIG['model_dir'], 'class_mapping.json')
    with open(mapping_path, 'w') as f:
        json.dump(class_mapping, f, indent=2)
    print(f"✅ Class mapping saved: {mapping_path}")


def load_model(model_path=None):
    """Load trained model"""
    if model_path is None:
        model_path = os.path.join(MODEL_CONFIG['model_dir'], MODEL_CONFIG['model_name'])
    
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model not found: {model_path}")
    
    model = tf.keras.models.load_model(model_path)
    print(f"✅ Model loaded: {model_path}")
    return model


def load_class_mapping():
    """Load disease class mapping"""
    mapping_path = os.path.join(MODEL_CONFIG['model_dir'], 'class_mapping.json')
    with open(mapping_path, 'r') as f:
        class_mapping = json.load(f)
    return {int(k): v for k, v in class_mapping.items()}


# ============================================================================
# PREDICTION
# ============================================================================

def predict_disease(model, image_array):
    """
    Predict disease from image
    Returns: disease_name, confidence, all_predictions
    """
    # Ensure image is in correct format
    if len(image_array.shape) == 3:
        image_array = np.expand_dims(image_array, axis=0)
    
    # Normalize if needed
    if image_array.max() > 1.0:
        image_array = image_array / 255.0
    
    # Get predictions
    predictions = model.predict(image_array, verbose=0)[0]
    confidence = np.max(predictions)
    predicted_class = np.argmax(predictions)
    
    disease_name = DISEASE_CLASSES[predicted_class]
    
    # Get all predictions with confidence
    all_predictions = {
        DISEASE_CLASSES[idx]: float(predictions[idx])
        for idx in range(len(DISEASE_CLASSES))
    }
    
    return disease_name, confidence, all_predictions


# ============================================================================
# MAIN TRAINING PIPELINE
# ============================================================================

def main():
    """
    Complete training pipeline
    """
    print("\n" + "🌾"*35)
    print("COTTON DISEASE CLASSIFICATION SYSTEM")
    print("🌾"*35 + "\n")
    
    print(f"⏰ Training started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
    
    # 1. Create dataset
    X, y = create_synthetic_dataset(num_samples_per_class=100)
    
    # 2. Split dataset
    X_train, X_val, X_test, y_train, y_val, y_test = split_dataset(
        X, y,
        test_size=MODEL_CONFIG['test_split'],
        val_size=MODEL_CONFIG['validation_split']
    )
    
    # 3. Apply data augmentation
    X_train_aug, y_train_aug = apply_data_augmentation(X_train, y_train)
    
    # 4. Train model
    model, history = train_model(
        X_train_aug, y_train_aug,
        X_val, y_val,
        use_transfer_learning=True
    )
    
    # 5. Evaluate model
    metrics = evaluate_model(model, X_test, y_test, X_val, y_val)
    
    # 6. Detect overfitting
    overfitting_status = detect_overfitting(history)
    
    # 7. Save model
    save_model(model)
    
    # 8. Test predictions
    print("\n" + "="*70)
    print("🧪 TEST PREDICTIONS")
    print("="*70 + "\n")
    
    test_sample = X_test[0:3]
    for idx, img in enumerate(test_sample):
        disease, confidence, predictions = predict_disease(model, img)
        print(f"Sample {idx+1}:")
        print(f"  Predicted: {disease} ({confidence*100:.2f}%)")
        print(f"  Top 3: {sorted(predictions.items(), key=lambda x: x[1], reverse=True)[:3]}")
        print()
    
    print(f"⏰ Training completed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("\n" + "✅"*35 + "\n")


if __name__ == '__main__':
    main()
