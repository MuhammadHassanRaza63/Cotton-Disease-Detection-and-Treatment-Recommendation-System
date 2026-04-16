// Detection specific functionality
// This file contains detection-related logic

document.addEventListener('DOMContentLoaded', function() {
    // Load recent detections
    loadRecentDetections();
});

async function loadRecentDetections() {
    try {
        const response = await fetch('/api/detections/history/');
        if (response.ok) {
            const detections = await response.json();
            displayRecentDetections(detections);
        }
    } catch (error) {
        console.error('Error loading recent detections:', error);
    }
}

function displayRecentDetections(detections) {
    // Optional: Display recent detection history
    // This can be shown in a separate section
}
