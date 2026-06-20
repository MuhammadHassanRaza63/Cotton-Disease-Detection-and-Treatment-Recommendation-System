#!/bin/bash
# ============================================================================
# 🌾 Train Cotton Disease ML Model (Linux/Mac)
# ============================================================================

echo ""
echo "🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾"
echo "    COTTON DISEASE AI - MODEL TRAINING"
echo "🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾"
echo ""

# Activate virtual environment
source env/bin/activate

# Check if we're in the correct directory
if [ ! -f "manage.py" ]; then
    echo "❌ Error: manage.py not found. Please run from cotton_disease_project directory"
    exit 1
fi

echo ""
echo "📚 Installing ML dependencies..."
pip install -q tensorflow==2.13.0 scikit-learn==1.3.0 matplotlib==3.7.2
if [ $? -ne 0 ]; then
    echo "❌ Failed to install dependencies"
    exit 1
fi
echo "✅ Dependencies installed"

echo ""
echo "🚀 Starting model training..."
echo "⏳ This will take 10-15 minutes. Please wait..."
echo ""

# Train the model using Django command
python manage.py train_model

if [ $? -ne 0 ]; then
    echo ""
    echo "❌ Model training failed!"
    exit 1
fi

echo ""
echo "✅ Model training completed successfully!"
echo ""
echo "📍 Model location: detection/models/cotton_disease_classifier.h5"
echo "📍 Class mapping: detection/models/class_mapping.json"
echo ""
echo "🚀 Your Django server now has AI-powered disease detection!"
echo ""
