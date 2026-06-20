@echo off
REM ============================================================================
REM 🌾 Train Cotton Disease ML Model
REM ============================================================================

echo.
echo 🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾
echo    COTTON DISEASE AI - MODEL TRAINING
echo 🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾🌾
echo.

REM Activate virtual environment
call env\Scripts\activate.bat

REM Check if we're in the correct directory
if not exist "manage.py" (
    echo ❌ Error: manage.py not found. Please run from cotton_disease_project directory
    pause
    exit /b 1
)

echo.
echo 📚 Installing ML dependencies...
pip install -q tensorflow==2.13.0 scikit-learn==1.3.0 matplotlib==3.7.2
if %ERRORLEVEL% neq 0 (
    echo ❌ Failed to install dependencies
    pause
    exit /b 1
)
echo ✅ Dependencies installed

echo.
echo 🚀 Starting model training...
echo ⏳ This will take 10-15 minutes. Please wait...
echo.

REM Train the model using Django command
python manage.py train_model

if %ERRORLEVEL% neq 0 (
    echo.
    echo ❌ Model training failed!
    pause
    exit /b 1
)

echo.
echo ✅ Model training completed successfully!
echo.
echo 📍 Model location: detection\models\cotton_disease_classifier.h5
echo 📍 Class mapping: detection\models\class_mapping.json
echo.
echo 🚀 Your Django server now has AI-powered disease detection!
echo.
pause
