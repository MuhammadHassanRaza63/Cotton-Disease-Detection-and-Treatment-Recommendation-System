// Language support
let currentLanguage = localStorage.getItem('language') || 'en';

// Set language on page load
document.addEventListener('DOMContentLoaded', function() {
    setLanguage(currentLanguage);
});

function setLanguage(lang) {
    currentLanguage = lang;
    localStorage.setItem('language', lang);
    
    // Update all elements with data attributes
    document.querySelectorAll('[data-en][data-ur]').forEach(element => {
        if (lang === 'en') {
            element.textContent = element.getAttribute('data-en');
        } else if (lang === 'ur') {
            element.textContent = element.getAttribute('data-ur');
            element.dir = 'rtl';
            element.style.textAlign = 'right';
        }
    });
    
    // Update language buttons
    document.querySelectorAll('.lang-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    event.target.classList.add('active');
    
    // Update body direction
    if (lang === 'ur') {
        document.body.dir = 'rtl';
    } else {
        document.body.dir = 'ltr';
    }
}

// Smooth scroll
function scrollToDetection() {
    document.getElementById('detection').scrollIntoView({ behavior: 'smooth' });
}

// File upload handling
const uploadBox = document.getElementById('uploadBox');
const imageInput = document.getElementById('imageInput');
const imagePreview = document.getElementById('imagePreview');
const previewImg = document.getElementById('previewImg');
const detectBtn = document.getElementById('detectBtn');

uploadBox.addEventListener('click', () => imageInput.click());

uploadBox.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadBox.style.borderColor = '#1e40af';
    uploadBox.style.background = 'white';
});

uploadBox.addEventListener('dragleave', () => {
    uploadBox.style.borderColor = '#2563eb';
    uploadBox.style.background = '#f9fafb';
});

uploadBox.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadBox.style.borderColor = '#2563eb';
    uploadBox.style.background = '#f9fafb';
    
    const files = e.dataTransfer.files;
    if (files.length > 0) {
        imageInput.files = files;
        handleImageSelect();
    }
});

imageInput.addEventListener('change', handleImageSelect);

function handleImageSelect() {
    const file = imageInput.files[0];
    if (file && file.type.startsWith('image/')) {
        const reader = new FileReader();
        reader.onload = (e) => {
            previewImg.src = e.target.result;
            uploadBox.style.display = 'none';
            imagePreview.style.display = 'block';
            detectBtn.style.display = 'inline-flex';
        };
        reader.readAsDataURL(file);
    }
}

function resetUpload() {
    imageInput.value = '';
    previewImg.src = '';
    imagePreview.style.display = 'none';
    uploadBox.style.display = 'block';
    detectBtn.style.display = 'none';
    document.getElementById('resultsArea').style.display = 'none';
    document.getElementById('loadingState').style.display = 'none';
}

// Detect disease
async function detectDisease() {
    const file = imageInput.files[0];
    if (!file) {
        alert('Please select an image');
        return;
    }

    const formData = new FormData();
    formData.append('image', file);

    document.getElementById('loadingState').style.display = 'block';
    document.getElementById('resultsArea').style.display = 'none';

    try {
        const response = await fetch('/api/detections/detect_disease/', {
            method: 'POST',
            body: formData
        });

        if (!response.ok) throw new Error('Detection failed');

        const result = await response.json();
        displayResults(result);
        document.getElementById('loadingState').style.display = 'none';
        document.getElementById('resultsArea').style.display = 'flex';

    } catch (error) {
        console.error('Error:', error);
        document.getElementById('loadingState').style.display = 'none';
        alert('Error detecting disease');
    }
}

function displayResults(detection) {
    const disease = detection.detected_disease;
    const confidence = detection.confidence_score * 100;
    const lang = currentLanguage;

    const resultsArea = document.getElementById('resultsArea');
    resultsArea.innerHTML = '';

    // Result Card
    const resultCard = document.createElement('div');
    resultCard.className = 'result-card';
    resultCard.innerHTML = `
        <h3>${lang === 'en' ? 'Detection Result' : 'شناخت کا نتیجہ'}</h3>
        <div class="disease-info">
            <h2>${lang === 'en' ? disease.name : disease.name_ur || disease.name}</h2>
            <div class="confidence">
                <span>${lang === 'en' ? 'Confidence' : 'اعتماد'}:</span>
                <div class="progress-bar">
                    <div class="progress-fill" style="width: ${confidence}%"></div>
                </div>
                <span>${Math.round(confidence)}%</span>
            </div>
            <p>${lang === 'en' ? disease.description : disease.description_ur || disease.description}</p>
            <div class="symptoms">
                <h4>${lang === 'en' ? 'Symptoms' : 'علامات'}:</h4>
                <p>${lang === 'en' ? disease.symptoms : disease.symptoms_ur || disease.symptoms}</p>
            </div>
        </div>
    `;
    resultsArea.appendChild(resultCard);

    // Treatments Card
    if (disease.treatments && disease.treatments.length > 0) {
        const treatmentCard = document.createElement('div');
        treatmentCard.className = 'treatment-card';
        treatmentCard.innerHTML = `<h3>${lang === 'en' ? 'Recommended Treatments' : 'تجویز کردہ علاجات'}</h3>`;

        disease.treatments.forEach(treatment => {
            const treatmentHTML = document.createElement('div');
            treatmentHTML.className = 'treatment-item';
            treatmentHTML.innerHTML = `
                <h4>${lang === 'en' ? treatment.treatment_name : treatment.treatment_name_ur || treatment.treatment_name}</h4>
                <p>${lang === 'en' ? treatment.description : treatment.description_ur || treatment.description}</p>
                <div class="treatment-info">
                    <div><strong>${lang === 'en' ? 'Pesticide' : 'آفت ناشک'}:</strong> ${lang === 'en' ? (treatment.pesticide_name || 'N/A') : (treatment.pesticide_name_ur || treatment.pesticide_name || 'N/A')}</div>
                    <div><strong>${lang === 'en' ? 'Dosage' : 'خوراک'}:</strong> ${lang === 'en' ? treatment.dosage : treatment.dosage_ur || treatment.dosage}</div>
                    <div><strong>${lang === 'en' ? 'Application' : 'درخواست'}:</strong> ${lang === 'en' ? treatment.application_method : treatment.application_method_ur || treatment.application_method}</div>
                    <div><strong>${lang === 'en' ? 'Duration' : 'مدت'}:</strong> ${treatment.duration_days} ${lang === 'en' ? 'days' : 'دن'}</div>
                    <div><strong>${lang === 'en' ? 'Effectiveness' : 'اثر پذیری'}:</strong> ${'⭐'.repeat(treatment.effectiveness)}</div>
                </div>
            `;
            treatmentCard.appendChild(treatmentHTML);
        });

        resultsArea.appendChild(treatmentCard);
    }

    // New Detection Button
    const btnContainer = document.createElement('div');
    btnContainer.style.textAlign = 'center';
    btnContainer.innerHTML = `
        <button class="btn btn-primary btn-lg" onclick="resetUpload()">
            <i class="fas fa-plus"></i>
            <span>${lang === 'en' ? 'New Detection' : 'نئی شناخت'}</span>
        </button>
    `;
    resultsArea.appendChild(btnContainer);
}
