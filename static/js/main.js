// Upload handling
const uploadArea = document.getElementById('uploadArea');
const imageInput = document.getElementById('imageInput');
const imagePreview = document.getElementById('imagePreview');
const previewImg = document.getElementById('previewImg');

// Drag and drop functionality
uploadArea.addEventListener('click', () => imageInput.click());

uploadArea.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadArea.style.borderColor = '#764ba2';
    uploadArea.style.background = '#f0f0f0';
});

uploadArea.addEventListener('dragleave', () => {
    uploadArea.style.borderColor = '#667eea';
    uploadArea.style.background = 'white';
});

uploadArea.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadArea.style.borderColor = '#667eea';
    uploadArea.style.background = 'white';
    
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
            imagePreview.style.display = 'block';
            uploadArea.style.display = 'none';
        };
        reader.readAsDataURL(file);
    } else {
        alert('Please select a valid image file');
    }
}

function resetUpload() {
    imageInput.value = '';
    previewImg.src = '';
    imagePreview.style.display = 'none';
    uploadArea.style.display = 'block';
    document.getElementById('resultsSection').style.display = 'none';
    document.getElementById('loadingSpinner').style.display = 'none';
}

// Disease detection
async function detectDisease() {
    const file = imageInput.files[0];
    if (!file) {
        alert('Please select an image first');
        return;
    }

    const formData = new FormData();
    formData.append('image', file);

    const loadingSpinner = document.getElementById('loadingSpinner');
    const resultsSection = document.getElementById('resultsSection');
    
    loadingSpinner.style.display = 'block';
    resultsSection.style.display = 'none';

    try {
        const response = await fetch('/api/detections/detect_disease/', {
            method: 'POST',
            body: formData
        });

        if (!response.ok) {
            throw new Error('Detection failed');
        }

        const result = await response.json();
        displayResults(result);
        loadingSpinner.style.display = 'none';
        resultsSection.style.display = 'block';

    } catch (error) {
        console.error('Error:', error);
        loadingSpinner.style.display = 'none';
        alert('Error detecting disease. Please try again.');
    }
}

function displayResults(detection) {
    const disease = detection.detected_disease;
    const confidence = detection.confidence_score * 100;

    // Update disease information
    document.getElementById('diseaseName').textContent = disease.name;
    document.getElementById('diseaseDescription').textContent = disease.description;
    document.getElementById('diseaseSymptoms').textContent = disease.symptoms;
    document.getElementById('confidenceText').textContent = Math.round(confidence) + '%';
    
    // Update confidence bar
    const confidenceBar = document.getElementById('confidenceBar');
    confidenceBar.style.width = confidence + '%';

    // Display treatments
    const treatmentsList = document.getElementById('treatmentsList');
    treatmentsList.innerHTML = '';

    if (disease.treatments && disease.treatments.length > 0) {
        disease.treatments.forEach(treatment => {
            const treatmentHTML = `
                <div class="treatment-item">
                    <h4>${treatment.treatment_name}</h4>
                    <p>${treatment.description}</p>
                    <div class="treatment-info">
                        <div>
                            <strong>Pesticide:</strong> ${treatment.pesticide_name || 'N/A'}
                        </div>
                        <div>
                            <strong>Dosage:</strong> ${treatment.dosage}
                        </div>
                        <div>
                            <strong>Application:</strong> ${treatment.application_method}
                        </div>
                        <div>
                            <strong>Duration:</strong> ${treatment.duration_days} days
                        </div>
                        <div>
                            <strong>Effectiveness:</strong> 
                            <span style="color: #667eea; font-weight: bold;">
                                ${'⭐'.repeat(treatment.effectiveness)}
                            </span>
                        </div>
                    </div>
                </div>
            `;
            treatmentsList.innerHTML += treatmentHTML;
        });
    } else {
        treatmentsList.innerHTML = '<p>No treatments available for this disease.</p>';
    }
}

// Scroll to detection section
function scrollToDetect() {
    document.getElementById('detect').scrollIntoView({ behavior: 'smooth' });
}

// Navigation scroll
document.querySelectorAll('.nav-link').forEach(link => {
    link.addEventListener('click', (e) => {
        e.preventDefault();
        const target = link.getAttribute('href');
        if (target) {
            document.querySelector(target).scrollIntoView({ behavior: 'smooth' });
        }
    });
});
