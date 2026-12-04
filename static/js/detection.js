// Detection functionality for SMS and Call pages

// SMS Detection
const detectBtn = document.getElementById('detectBtn');
const clearBtn = document.getElementById('clearBtn');
const smsInput = document.getElementById('smsInput');

if (detectBtn) {
    detectBtn.addEventListener('click', async () => {
        const message = smsInput.value.trim();

        if (!message) {
            alert('Please enter an SMS message');
            return;
        }

        showLoading();

        try {
            const response = await fetch('/api/detect-sms', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ message })
            });

            const result = await response.json();

            if (response.ok) {
                displayResult(result);
            } else {
                alert('Error: ' + (result.error || 'Unknown error'));
                hideLoading();
            }
        } catch (error) {
            alert('Error analyzing message: ' + error.message);
            hideLoading();
        }
    });
}

if (clearBtn) {
    clearBtn.addEventListener('click', () => {
        smsInput.value = '';
        hideElement('resultCard');
        showElement('placeholderCard');
    });
}

function showLoading() {
    hideElement('placeholderCard');
    hideElement('resultCard');
    showElement('loadingCard');
}

function hideLoading() {
    hideElement('loadingCard');
}

function displayResult(result) {
    hideLoading();
    hideElement('placeholderCard');
    showElement('resultCard');

    // Set risk indicator
    setRiskIndicator(result.risk_level, result.risk_score);

    // Set details
    document.getElementById('confidence').textContent = Math.round(result.confidence * 100) + '%';
    document.getElementById('detectedLanguage').textContent = result.language_name + ' (' + result.detected_language.toUpperCase() + ')';
    document.getElementById('mlPrediction').textContent = result.ml_prediction.charAt(0).toUpperCase() + result.ml_prediction.slice(1);

    // Set explanation
    document.getElementById('explanation').textContent = result.explanation;

    // Display keywords
    displayKeywords(result.keywords_found);

    // Display patterns
    displayPatterns(result.urls_found, result.phones_found);
}

// Call Detection (Text)
const detectCallBtn = document.getElementById('detectCallBtn');
const clearCallBtn = document.getElementById('clearCallBtn');
const callInput = document.getElementById('callInput');

if (detectCallBtn) {
    detectCallBtn.addEventListener('click', async () => {
        const transcript = callInput.value.trim();

        if (!transcript) {
            alert('Please enter a call transcript');
            return;
        }

        showCallLoading();

        try {
            const response = await fetch('/api/detect-call-text', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ transcript })
            });

            const result = await response.json();

            if (response.ok) {
                displayCallResult(result);
            } else {
                alert('Error: ' + (result.error || 'Unknown error'));
                hideCallLoading();
            }
        } catch (error) {
            alert('Error analyzing call: ' + error.message);
            hideCallLoading();
        }
    });
}

if (clearCallBtn) {
    clearCallBtn.addEventListener('click', () => {
        if (callInput) callInput.value = '';
        hideElement('callResultCard');
        showElement('callPlaceholderCard');

        // Reset audio upload if exists
        const audioInput = document.getElementById('audioInput');
        const fileUploadArea = document.getElementById('fileUploadArea');
        const fileInfo = document.getElementById('fileInfo');
        const uploadBtn = document.getElementById('uploadBtn');

        if (audioInput) audioInput.value = '';
        if (fileUploadArea) fileUploadArea.style.display = 'flex';
        if (fileInfo) fileInfo.style.display = 'none';
        if (uploadBtn) uploadBtn.style.display = 'none';
    });
}

function showCallLoading(message = 'Analyzing call...') {
    hideElement('callPlaceholderCard');
    hideElement('callResultCard');
    showElement('callLoadingCard');

    const loadingText = document.getElementById('loadingText');
    if (loadingText) {
        loadingText.textContent = message;
    }
}

function hideCallLoading() {
    hideElement('callLoadingCard');
}

function displayCallResult(result, showTranscript = false) {
    hideCallLoading();
    hideElement('callPlaceholderCard');
    showElement('callResultCard');

    // Show transcript if from audio
    if (showTranscript && result.transcript) {
        const transcriptSection = document.getElementById('transcriptSection');
        const transcriptText = document.getElementById('transcriptText');
        transcriptText.textContent = result.transcript;
        showElement(transcriptSection);
    }

    // Set risk indicator
    const indicator = document.getElementById('callRiskIndicator');
    const icon = document.getElementById('callRiskIcon');
    const levelText = document.getElementById('callRiskLevel');
    const scoreText = document.getElementById('callRiskScore');

    indicator.classList.remove('safe', 'suspicious', 'highrisk');
    const levelLower = result.risk_level.toLowerCase().replace('-', '');
    indicator.classList.add(levelLower);

    const icons = {
        'safe': '✅',
        'suspicious': '⚠️',
        'highrisk': '🚨'
    };
    icon.textContent = icons[levelLower] || '🛡️';
    levelText.textContent = result.risk_level;
    scoreText.textContent = Math.round(result.risk_score * 100) + '%';

    // Set details
    document.getElementById('callConfidence').textContent = Math.round(result.confidence * 100) + '%';
    document.getElementById('callLanguage').textContent = result.language_name + ' (' + result.detected_language.toUpperCase() + ')';

    // Set explanation
    document.getElementById('callExplanation').textContent = result.explanation;

    // Display keywords
    displayKeywords(result.keywords_found, 'call');
}

// Allow Enter key to submit
if (smsInput) {
    smsInput.addEventListener('keydown', (e) => {
        if (e.ctrlKey && e.key === 'Enter') {
            detectBtn.click();
        }
    });
}

if (callInput) {
    callInput.addEventListener('keydown', (e) => {
        if (e.ctrlKey && e.key === 'Enter') {
            detectCallBtn.click();
        }
    });
}
