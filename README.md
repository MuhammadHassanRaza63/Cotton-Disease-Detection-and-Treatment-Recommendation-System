# Cotton Disease Detection and Treatment Recommendation System

A Django-based web application for detecting cotton diseases using AI and providing treatment recommendations.

## Project Structure

```
cotton_disease_project/
├── manage.py
├── requirements.txt
├── cotton_disease_project/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── __init__.py
├── detection/
│   ├── models.py
│   ├── views.py
│   ├── serializers.py
│   ├── urls.py
│   ├── admin.py
│   └── __init__.py
├── templates/
│   ├── index.html
│   └── results.html
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
└── media/
    └── uploads/
```

## Features

- **AI Disease Detection**: Detect cotton diseases from leaf images
- **Treatment Recommendations**: Get personalized treatment plans
- **Disease Database**: Comprehensive database of cotton diseases
- **History Tracking**: Keep track of detections
- **Responsive UI**: Mobile-friendly interface
- **REST API**: Full REST API for integrations

## Installation

### 1. Create Virtual Environment
```bash
py -3.12 -m venv env_py312
.\env_py312\Scripts\Activate.ps1
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Populate Sample Data
```bash
python populate_data.py
```

### 5. Create Superuser
```bash
python manage.py createsuperuser
```

### 6. Run Server
```bash
python manage.py runserver
```

Visit `http://localhost:8000/api/index/` in your browser.

## API Endpoints

### Diseases
- `GET /api/diseases/` - List all diseases
- `GET /api/diseases/{id}/` - Get disease details

### Treatments
- `GET /api/treatments/` - List all treatments
- `GET /api/treatments/by_disease/?disease_id={id}` - Get treatments for a disease

### Detection
- `POST /api/detections/detect_disease/` - Upload image and detect disease
- `GET /api/detections/history/` - Get detection history

## Admin Panel

Access the Django admin panel at `/admin/` to manage diseases and treatments.

## Requirements

- Python 3.12+
- Django 4.2.0
- Django REST Framework 3.14.0
- Pillow 10.0.0
- django-cors-headers 4.0.0

## Future Enhancements

- Integrate TensorFlow model for real disease detection
- Add user authentication and profiles
- Mobile app development
- SMS/Email notifications
- Weather integration
- Pest detection
- Multilingual support

## Support

For issues or questions, please contact the development team.
