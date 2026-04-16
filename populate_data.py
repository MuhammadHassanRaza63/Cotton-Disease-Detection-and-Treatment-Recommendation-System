import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cotton_disease_project.settings')
django.setup()

from detection.models import DiseaseType, Treatment

# Clear existing data
DiseaseType.objects.all().delete()

# Create cotton diseases with Urdu translations
diseases_data = [
    {
        'name': 'Bacterial Blight',
        'name_ur': 'بیکٹیریل جھلساؤ',
        'description': 'Bacterial infection causing lesions on leaves',
        'description_ur': 'پتیوں پر زخم پیدا کرنے والا بیکٹیریل انفیکشن',
        'symptoms': 'Water-soaked lesions, yellowing of leaves, leaf defoliation',
        'symptoms_ur': 'پانی میں بھگے ہوئے زخم، پتیوں کی پیلی پڑجانا، پتیوں کا ریزنا',
        'severity_level': 3
    },
    {
        'name': 'Leaf Spot',
        'name_ur': 'پتے پر دھبے',
        'description': 'Fungal disease causing brown spots on leaves',
        'description_ur': 'پتیوں پر بھورے دھبے پیدا کرنے والی فنگل بیماری',
        'symptoms': 'Brown spots with yellow halo, leaf yellowing, early leaf drop',
        'symptoms_ur': 'پیلے ہالے کے ساتھ بھورے دھبے، پتیوں کا پیلا پڑنا، جلدی پتیاں گرنا',
        'severity_level': 2
    },
    {
        'name': 'Anthracnose',
        'name_ur': 'انتھریکنوز',
        'description': 'Fungal infection affecting leaves and bolls',
        'description_ur': 'پتیوں اور کپاس کے فولوں کو متاثر کرنے والا فنگل انفیکشن',
        'symptoms': 'Dark lesions on leaves and bolls, fruit rot, leaf spots',
        'symptoms_ur': 'پتیوں اور فولوں پر سیاہ زخم، پھل کی سڑن، پتے پر دھبے',
        'severity_level': 2
    },
    {
        'name': 'Powdery Mildew',
        'name_ur': 'سفید چھاپ مرض',
        'description': 'White fungal coating on leaves',
        'description_ur': 'پتیوں پر سفید فنگل کی تہ',
        'symptoms': 'White powder on leaves, leaf curling, reduced photosynthesis',
        'symptoms_ur': 'پتیوں پر سفید پاؤڈر، پتیوں کا مڑنا، کمزور روشنی سنشلیشن',
        'severity_level': 2
    },
    {
        'name': 'Root Rot',
        'name_ur': 'جڑ کی سڑن',
        'description': 'Fungal disease affecting plant roots',
        'description_ur': 'پودے کی جڑوں کو متاثر کرنے والی فنگل بیماری',
        'symptoms': 'Wilting, stunted growth, root decay, plant death',
        'symptoms_ur': 'پودے کا مرجھانا، سست نمو، جڑ کی سڑن، پودے کی موت',
        'severity_level': 3
    },
    {
        'name': 'Healthy Plant',
        'name_ur': 'صحت مند پودہ',
        'description': 'No disease detected',
        'description_ur': 'کوئی بیماری دیکھی نہ گئی',
        'symptoms': 'Green leaves, normal growth, no visible lesions',
        'symptoms_ur': 'سبز پتیاں، معمولی نمو، کوئی زخم نہیں',
        'severity_level': 1
    },
]

# Create diseases and treatments
for disease_data in diseases_data:
    disease = DiseaseType.objects.create(**disease_data)
    
    # Add treatments based on disease type
    if disease.name == 'Bacterial Blight':
        treatments = [
            {
                'treatment_name': 'Copper Spray',
                'treatment_name_ur': 'تانبہ کا سپرے',
                'description': 'Apply copper sulfate solution to affected leaves',
                'description_ur': 'متاثرہ پتیوں پر تانبہ سلفیٹ کا محلول لگائیں',
                'pesticide_name': 'Copper Sulfate',
                'pesticide_name_ur': 'تانبہ سلفیٹ',
                'dosage': '2-3 kg/ha',
                'dosage_ur': '2-3 کلوگرام فی ہیکٹر',
                'application_method': 'Foliar spray',
                'application_method_ur': 'پتوں پر سپرے',
                'duration_days': 14,
                'effectiveness': 3
            },
            {
                'treatment_name': 'Antibiotic Treatment',
                'treatment_name_ur': 'اینٹی بائیوٹک علاج',
                'description': 'Use streptomycin antibiotic',
                'description_ur': 'سٹریپٹومائسن اینٹی بائیوٹک استعمال کریں',
                'pesticide_name': 'Streptomycin',
                'pesticide_name_ur': 'سٹریپٹومائسن',
                'dosage': '100-150 ppm',
                'dosage_ur': '100-150 پی پی ایم',
                'application_method': 'Foliar spray',
                'application_method_ur': 'پتوں پر سپرے',
                'duration_days': 21,
                'effectiveness': 2
            },
        ]
    elif disease.name == 'Leaf Spot':
        treatments = [
            {
                'treatment_name': 'Fungicide Application',
                'treatment_name_ur': 'فنگسائیڈ کی درخواست',
                'description': 'Apply Mancozeb fungicide',
                'description_ur': 'منکوزیب فنگسائیڈ لگائیں',
                'pesticide_name': 'Mancozeb',
                'pesticide_name_ur': 'منکوزیب',
                'dosage': '2.5 kg/ha',
                'dosage_ur': '2.5 کلوگرام فی ہیکٹر',
                'application_method': 'Foliar spray',
                'application_method_ur': 'پتوں پر سپرے',
                'duration_days': 10,
                'effectiveness': 3
            },
            {
                'treatment_name': 'Sulfur Dust',
                'treatment_name_ur': 'سلفر کا پاؤڈر',
                'description': 'Use sulfur dust for disease control',
                'description_ur': 'بیماری کے کنٹرول کے لیے سلفر پاؤڈر استعمال کریں',
                'pesticide_name': 'Sulfur',
                'pesticide_name_ur': 'سلفر',
                'dosage': '3 kg/ha',
                'dosage_ur': '3 کلوگرام فی ہیکٹر',
                'application_method': 'Dusting',
                'application_method_ur': 'پاؤڈر کھڑکانا',
                'duration_days': 7,
                'effectiveness': 2
            },
        ]
    elif disease.name == 'Anthracnose':
        treatments = [
            {
                'treatment_name': 'Carbendazim Spray',
                'treatment_name_ur': 'کاربنڈازیم سپرے',
                'description': 'Apply Carbendazim fungicide',
                'description_ur': 'کاربنڈازیم فنگسائیڈ لگائیں',
                'pesticide_name': 'Carbendazim',
                'pesticide_name_ur': 'کاربنڈازیم',
                'dosage': '0.5 kg/ha',
                'dosage_ur': '0.5 کلوگرام فی ہیکٹر',
                'application_method': 'Foliar spray',
                'application_method_ur': 'پتوں پر سپرے',
                'duration_days': 12,
                'effectiveness': 3
            },
            {
                'treatment_name': 'Trichoderma Treatment',
                'treatment_name_ur': 'ٹریکوڈرما علاج',
                'description': 'Soil application of Trichoderma',
                'description_ur': 'مٹی میں ٹریکوڈرما لگائیں',
                'pesticide_name': 'Trichoderma',
                'pesticide_name_ur': 'ٹریکوڈرما',
                'dosage': '1 kg/ha',
                'dosage_ur': '1 کلوگرام فی ہیکٹر',
                'application_method': 'Soil application',
                'application_method_ur': 'مٹی میں لگانا',
                'duration_days': 30,
                'effectiveness': 2
            },
        ]
    elif disease.name == 'Powdery Mildew':
        treatments = [
            {
                'treatment_name': 'Sulfur Spray',
                'treatment_name_ur': 'سلفر سپرے',
                'description': 'Apply sulfur spray for mildew control',
                'description_ur': 'سفید چھاپ کے کنٹرول کے لیے سلفر سپرے لگائیں',
                'pesticide_name': 'Sulfur',
                'pesticide_name_ur': 'سلفر',
                'dosage': '2.5 kg/ha',
                'dosage_ur': '2.5 کلوگرام فی ہیکٹر',
                'application_method': 'Foliar spray',
                'application_method_ur': 'پتوں پر سپرے',
                'duration_days': 7,
                'effectiveness': 3
            },
            {
                'treatment_name': 'Neem Oil Spray',
                'treatment_name_ur': 'نیم کا تیل سپرے',
                'description': 'Use neem oil for organic control',
                'description_ur': 'نیم کے تیل سے ارگانک کنٹرول کے لیے',
                'pesticide_name': 'Neem Oil',
                'pesticide_name_ur': 'نیم کا تیل',
                'dosage': '3-5%',
                'dosage_ur': '3-5 فیصد',
                'application_method': 'Foliar spray',
                'application_method_ur': 'پتوں پر سپرے',
                'duration_days': 10,
                'effectiveness': 2
            },
        ]
    elif disease.name == 'Root Rot':
        treatments = [
            {
                'treatment_name': 'Fungicide Drench',
                'treatment_name_ur': 'فنگسائیڈ ڈرنچ',
                'description': 'Soil drench with metalaxyl',
                'description_ur': 'میٹالاکسل سے مٹی میں ڈرنچ',
                'pesticide_name': 'Metalaxyl',
                'pesticide_name_ur': 'میٹالاکسل',
                'dosage': '0.5 kg/ha',
                'dosage_ur': '0.5 کلوگرام فی ہیکٹر',
                'application_method': 'Soil drench',
                'application_method_ur': 'مٹی میں ڈرنچ',
                'duration_days': 20,
                'effectiveness': 2
            },
            {
                'treatment_name': 'Soil Sterilization',
                'treatment_name_ur': 'مٹی کی تطہیر',
                'description': 'Sterilize soil with dazomet',
                'description_ur': 'ڈازومیٹ سے مٹی کو تطہیر کریں',
                'pesticide_name': 'Dazomet',
                'pesticide_name_ur': 'ڈازومیٹ',
                'dosage': '2-3 kg/ha',
                'dosage_ur': '2-3 کلوگرام فی ہیکٹر',
                'application_method': 'Soil incorporation',
                'application_method_ur': 'مٹی میں شامل کرنا',
                'duration_days': 45,
                'effectiveness': 3
            },
        ]
    else:  # Healthy Plant
        treatments = [
            {
                'treatment_name': 'Regular Monitoring',
                'treatment_name_ur': 'باقاعدہ نگرانی',
                'description': 'Regular visual inspection of plants',
                'description_ur': 'پودوں کی باقاعدہ نگرانی',
                'pesticide_name': 'N/A',
                'pesticide_name_ur': 'نہیں',
                'dosage': 'N/A',
                'dosage_ur': 'نہیں',
                'application_method': 'Visual inspection',
                'application_method_ur': 'دیکھ بھال',
                'duration_days': 7,
                'effectiveness': 1
            },
            {
                'treatment_name': 'Preventive Spray',
                'treatment_name_ur': 'روک تھام کا سپرے',
                'description': 'Preventive spray with Bordeaux mixture',
                'description_ur': 'بورڈو مکسچر سے روک تھام کا سپرے',
                'pesticide_name': 'Bordeaux Mixture',
                'pesticide_name_ur': 'بورڈو مکسچر',
                'dosage': '1%',
                'dosage_ur': '1 فیصد',
                'application_method': 'Foliar spray',
                'application_method_ur': 'پتوں پر سپرے',
                'duration_days': 14,
                'effectiveness': 1
            },
        ]
    
    for treatment in treatments:
        treatment['disease'] = disease
        Treatment.objects.create(**treatment)

print("✓ Database initialized with cotton diseases and treatments!")
print("✓ All Urdu translations added successfully!")
