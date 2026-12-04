// Main JavaScript for Scam Detection System

// Auto-hide flash messages after 5 seconds
document.addEventListener('DOMContentLoaded', () => {
    const flashMessages = document.querySelectorAll('.flash-message');
    flashMessages.forEach(msg => {
        setTimeout(() => {
            msg.style.animation = 'slideOut 0.3s';
            setTimeout(() => msg.remove(), 300);
        }, 5000);
    });
});

// Utility functions
function showElement(element) {
    if (typeof element === 'string') {
        element = document.getElementById(element);
    }
    if (element) element.style.display = 'block';
}

function hideElement(element) {
    if (typeof element === 'string') {
        element = document.getElementById(element);
    }
    if (element) element.style.display = 'none';
}

function setRiskIndicator(level, score) {
    const indicator = document.getElementById('riskIndicator');
    const icon = document.getElementById('riskIcon');
    const levelText = document.getElementById('riskLevel');
    const scoreText = document.getElementById('riskScore');

    // Remove all risk classes
    indicator.classList.remove('safe', 'suspicious', 'highrisk');

    // Add appropriate class and content
    const levelLower = level.toLowerCase().replace('-', '');
    indicator.classList.add(levelLower);

    // Set icon
    const icons = {
        'safe': '✅',
        'suspicious': '⚠️',
        'highrisk': '🚨'
    };
    icon.textContent = icons[levelLower] || '🛡️';

    // Set text
    levelText.textContent = level;
    scoreText.textContent = Math.round(score * 100) + '%';
}

function displayKeywords(keywords, prefix = '') {
    // Helper to construct ID with correct camelCase
    const getId = (suffix) => {
        if (!prefix) return suffix.charAt(0).toLowerCase() + suffix.slice(1);
        return prefix + suffix;
    };

    const highSection = document.getElementById(getId('KeywordsHigh'));
    const suspiciousSection = document.getElementById(getId('KeywordsSuspicious'));
    const legitSection = document.getElementById(getId('KeywordsLegit'));
    const keywordsSection = document.getElementById(getId('KeywordsSection'));

    let hasKeywords = false;

    // High-risk keywords
    if (keywords.high_risk && keywords.high_risk.length > 0) {
        highSection.innerHTML = '<strong style="color: var(--danger-color);">High-Risk:</strong> ' +
            keywords.high_risk.map(k => `<span class="keyword-badge keyword-high">${k}</span>`).join('');
        hasKeywords = true;
    } else {
        highSection.innerHTML = '';
    }

    // Suspicious keywords
    if (keywords.suspicious && keywords.suspicious.length > 0) {
        suspiciousSection.innerHTML = '<strong style="color: var(--warning-color);">Suspicious:</strong> ' +
            keywords.suspicious.map(k => `<span class="keyword-badge keyword-suspicious">${k}</span>`).join('');
        hasKeywords = true;
    } else {
        suspiciousSection.innerHTML = '';
    }

    // Legitimate keywords
    if (keywords.legitimate && keywords.legitimate.length > 0) {
        legitSection.innerHTML = '<strong style="color: var(--success-color);">Legitimate:</strong> ' +
            keywords.legitimate.map(k => `<span class="keyword-badge keyword-legit">${k}</span>`).join('');
        hasKeywords = true;
    } else {
        legitSection.innerHTML = '';
    }

    if (hasKeywords) {
        showElement(keywordsSection);
    }
}

function displayPatterns(urls, phones) {
    const urlsList = document.getElementById('urlsList');
    const phonesList = document.getElementById('phonesList');
    const patternsSection = document.getElementById('patternsSection');

    let hasPatterns = false;

    if (urls && urls.length > 0) {
        urlsList.innerHTML = '<strong>URLs Found:</strong> ' +
            urls.map(u => `<code style="background: var(--bg-dark); padding: 0.25rem 0.5rem; border-radius: 0.25rem; margin: 0.25rem;">${u}</code>`).join('');
        hasPatterns = true;
    } else {
        urlsList.innerHTML = '';
    }

    if (phones && phones.length > 0) {
        phonesList.innerHTML = '<strong>Phone Numbers:</strong> ' +
            phones.map(p => `<code style="background: var(--bg-dark); padding: 0.25rem 0.5rem; border-radius: 0.25rem; margin: 0.25rem;">${p}</code>`).join('');
        hasPatterns = true;
    } else {
        phonesList.innerHTML = '';
    }

    if (hasPatterns) {
        showElement(patternsSection);
    }
}

// Smooth scroll for anchor links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Add animation on scroll
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

// Observe feature cards and other animated elements
document.addEventListener('DOMContentLoaded', () => {
    const animatedElements = document.querySelectorAll('.feature-card, .step-card, .tip-card');
    animatedElements.forEach(el => {
        el.style.opacity = '0';
        el.style.transform = 'translateY(20px)';
        el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
        observer.observe(el);
    });
});
