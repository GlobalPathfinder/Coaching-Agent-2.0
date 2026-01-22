/**
 * Coaching Agent 2.0 - Web Interface JavaScript
 * Handles all dynamic interactions and API communication
 */

// Global state
let currentRoadmap = null;

// DOM Elements
const introSection = document.getElementById('introSection');
const formSection = document.getElementById('formSection');
const loadingSection = document.getElementById('loadingSection');
const resultsSection = document.getElementById('resultsSection');
const errorSection = document.getElementById('errorSection');
const profileForm = document.getElementById('profileForm');

/**
 * Initialize app on page load
 */
document.addEventListener('DOMContentLoaded', () => {
    console.log('Coaching Agent 2.0 - Web Interface Loaded');

    // Setup form submission handler
    if (profileForm) {
        profileForm.addEventListener('submit', handleFormSubmit);
    }

    // Check API health
    checkHealth();
});

/**
 * Check API health status
 */
async function checkHealth() {
    try {
        const response = await fetch('/api/health');
        const data = await response.json();
        console.log('API Health:', data);

        if (data.demo_mode) {
            showNotification('Running in demo mode - configure GEMINI_API_KEY for AI-powered analysis', 'info');
        }
    } catch (error) {
        console.error('Health check failed:', error);
    }
}

/**
 * Start coaching flow - show form
 */
function startCoaching() {
    hideAllSections();
    formSection.classList.remove('hidden');
    smoothScrollToTop();
}

/**
 * Go back to intro
 */
function backToIntro() {
    hideAllSections();
    introSection.classList.remove('hidden');
    smoothScrollToTop();
}

/**
 * Handle form submission
 */
async function handleFormSubmit(event) {
    event.preventDefault();

    // Collect form data
    const formData = new FormData(profileForm);
    const userData = {};

    for (let [key, value] of formData.entries()) {
        userData[key] = value.trim();
    }

    // Validate required fields
    const requiredFields = [
        'job_title', 'company', 'experience', 'values',
        'interests', 'goals', 'scenario_1', 'scenario_2', 'scenario_3'
    ];

    for (let field of requiredFields) {
        if (!userData[field]) {
            showError(`Please fill in all required fields: ${field}`);
            return;
        }
    }

    // Show loading state
    hideAllSections();
    loadingSection.classList.remove('hidden');
    animateLoadingSteps();
    smoothScrollToTop();

    try {
        // Call API to generate roadmap
        const response = await fetch('/api/generate-roadmap', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(userData)
        });

        const result = await response.json();

        if (result.success) {
            currentRoadmap = result;
            displayRoadmap(result);
        } else {
            showError(result.error || 'Failed to generate roadmap');
        }
    } catch (error) {
        console.error('Error generating roadmap:', error);
        showError('Network error. Please check your connection and try again.');
    }
}

/**
 * Animate loading steps
 */
function animateLoadingSteps() {
    const steps = document.querySelectorAll('.loading-step');

    steps.forEach((step, index) => {
        setTimeout(() => {
            step.classList.add('active');
        }, index * 1000);
    });
}

/**
 * Display roadmap results
 */
function displayRoadmap(result) {
    hideAllSections();
    resultsSection.classList.remove('hidden');

    // Update metadata
    const scenariosCount = document.getElementById('scenariosCount');
    const timestamp = document.getElementById('timestamp');

    if (scenariosCount) {
        scenariosCount.textContent = `${result.scenarios_analyzed || 3} Scenarios Analyzed`;
    }

    if (timestamp) {
        const date = new Date(result.timestamp);
        timestamp.textContent = `Generated ${formatTimestamp(date)}`;
    }

    // Convert markdown-style roadmap to HTML
    const roadmapContent = document.getElementById('roadmapContent');
    if (roadmapContent) {
        roadmapContent.innerHTML = convertMarkdownToHTML(result.roadmap);
    }

    smoothScrollToTop();
}

/**
 * Convert markdown-style text to HTML
 */
function convertMarkdownToHTML(text) {
    // Simple markdown converter for roadmap display
    let html = text;

    // Headers
    html = html.replace(/^# (.+)$/gm, '<h1>$1</h1>');
    html = html.replace(/^## (.+)$/gm, '<h2>$1</h2>');
    html = html.replace(/^### (.+)$/gm, '<h3>$1</h3>');
    html = html.replace(/^#### (.+)$/gm, '<h4>$1</h4>');

    // Bold
    html = html.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>');

    // Italic
    html = html.replace(/\*(.+?)\*/g, '<em>$1</em>');

    // Horizontal rules
    html = html.replace(/^---$/gm, '<hr>');

    // Lists - bullets
    html = html.replace(/^- (.+)$/gm, '<li>$1</li>');
    html = html.replace(/^• (.+)$/gm, '<li>$1</li>');

    // Wrap consecutive list items in ul
    html = html.replace(/(<li>.+<\/li>\n?)+/g, '<ul>$&</ul>');

    // Paragraphs
    html = html.split('\n\n').map(para => {
        // Skip if already wrapped in tags
        if (para.match(/^<[h|u|o|d]/)) {
            return para;
        }
        return para.trim() ? `<p>${para.trim()}</p>` : '';
    }).join('\n');

    return html;
}

/**
 * Format timestamp for display
 */
function formatTimestamp(date) {
    const now = new Date();
    const diffMs = now - date;
    const diffMins = Math.floor(diffMs / 60000);

    if (diffMins < 1) return 'just now';
    if (diffMins < 60) return `${diffMins} minute${diffMins > 1 ? 's' : ''} ago`;

    const diffHours = Math.floor(diffMins / 60);
    if (diffHours < 24) return `${diffHours} hour${diffHours > 1 ? 's' : ''} ago`;

    return date.toLocaleDateString();
}

/**
 * Show error message
 */
function showError(message) {
    hideAllSections();
    errorSection.classList.remove('hidden');

    const errorMessage = document.getElementById('errorMessage');
    if (errorMessage) {
        errorMessage.textContent = message;
    }

    smoothScrollToTop();
}

/**
 * Hide all sections
 */
function hideAllSections() {
    introSection.classList.add('hidden');
    formSection.classList.add('hidden');
    loadingSection.classList.add('hidden');
    resultsSection.classList.add('hidden');
    errorSection.classList.add('hidden');
}

/**
 * Smooth scroll to top
 */
function smoothScrollToTop() {
    window.scrollTo({
        top: 0,
        behavior: 'smooth'
    });
}

/**
 * Print roadmap
 */
function printRoadmap() {
    window.print();
}

/**
 * Download roadmap as text file
 */
function downloadRoadmap() {
    if (!currentRoadmap) {
        alert('No roadmap to download');
        return;
    }

    const content = currentRoadmap.roadmap;
    const blob = new Blob([content], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `career-roadmap-${new Date().toISOString().split('T')[0]}.txt`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
}

/**
 * Show notification
 */
function showNotification(message, type = 'info') {
    // Create notification element
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.textContent = message;
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: ${type === 'info' ? '#3b82f6' : '#ef4444'};
        color: white;
        padding: 1rem 1.5rem;
        border-radius: 0.5rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        z-index: 1000;
        animation: slideIn 0.3s ease-out;
        max-width: 400px;
    `;

    document.body.appendChild(notification);

    // Auto-remove after 5 seconds
    setTimeout(() => {
        notification.style.animation = 'slideOut 0.3s ease-out';
        setTimeout(() => {
            document.body.removeChild(notification);
        }, 300);
    }, 5000);
}

/**
 * Add animation styles
 */
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from {
            transform: translateX(400px);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }

    @keyframes slideOut {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(400px);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);

// Export functions for inline onclick handlers
window.startCoaching = startCoaching;
window.backToIntro = backToIntro;
window.printRoadmap = printRoadmap;
window.downloadRoadmap = downloadRoadmap;
