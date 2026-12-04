import re
import json
import os
from modules.ml_model import ScamDetectionModel
from modules.language_processor import LanguageProcessor
from config import Config


class SMSDetector:
    """SMS scam detection with NLP and pattern matching"""
    
    def __init__(self):
        # Load ML model
        self.model = ScamDetectionModel(
            model_path=Config.SMS_MODEL_PATH,
            vectorizer_path=Config.VECTORIZER_PATH
        )
        
        # Load scam patterns
        patterns_path = os.path.join(Config.BASE_DIR, 'data', 'scam_patterns.json')
        with open(patterns_path, 'r', encoding='utf-8') as f:
            self.patterns = json.load(f)
        
        # Initialize language processor
        self.lang_processor = LanguageProcessor()
    
    def extract_urls(self, text):
        """Extract URLs from text"""
        url_pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
        urls = re.findall(url_pattern, text)
        
        # Also check for common URL patterns without http
        domain_pattern = r'\b(?:www\.)?[a-zA-Z0-9-]+\.(?:com|in|org|net|co|io)\b'
        domains = re.findall(domain_pattern, text.lower())
        
        return urls + domains
    
    def extract_phone_numbers(self, text):
        """Extract phone numbers from text"""
        # Indian phone number patterns
        phone_pattern = r'\b(?:\+91|91)?[6-9]\d{9}\b'
        phones = re.findall(phone_pattern, text)
        
        return phones
    
    def find_keywords(self, text, language='en'):
        """Find scam keywords in text"""
        text_lower = text.lower()
        
        found_keywords = {
            'high_risk': [],
            'suspicious': [],
            'legitimate': []
        }
        
        # Get language-specific patterns
        lang_patterns = self.patterns.get(language, self.patterns['english'])
        
        # Check high-risk keywords
        for keyword in lang_patterns.get('high_risk_keywords', []):
            if keyword.lower() in text_lower:
                found_keywords['high_risk'].append(keyword)
        
        # Check suspicious keywords
        for keyword in lang_patterns.get('suspicious_keywords', []):
            if keyword.lower() in text_lower:
                found_keywords['suspicious'].append(keyword)
        
        # Check legitimate indicators
        for keyword in lang_patterns.get('legitimate_indicators', []):
            if keyword.lower() in text_lower:
                found_keywords['legitimate'].append(keyword)
        
        return found_keywords
    
    def calculate_risk_score(self, ml_result, keywords, urls, phones):
        """Calculate overall risk score"""
        # Start with ML model confidence
        base_score = ml_result['probabilities'].get('scam', 0)
        
        # Adjust based on keywords
        keyword_boost = 0
        keyword_boost += len(keywords['high_risk']) * 0.15
        keyword_boost += len(keywords['suspicious']) * 0.08
        keyword_boost -= len(keywords['legitimate']) * 0.05
        
        # Adjust based on URLs (suspicious)
        url_boost = min(len(urls) * 0.1, 0.2)
        
        # Adjust based on phone numbers (suspicious)
        phone_boost = min(len(phones) * 0.08, 0.15)
        
        # Calculate final score
        risk_score = base_score + keyword_boost + url_boost + phone_boost
        
        # Clamp between 0 and 1
        risk_score = max(0, min(1, risk_score))
        
        return risk_score
    
    def classify_risk(self, risk_score):
        """Classify risk level based on score"""
        if risk_score >= Config.HIGH_RISK_THRESHOLD:
            return 'High-Risk'
        elif risk_score >= Config.SUSPICIOUS_THRESHOLD:
            return 'Suspicious'
        else:
            return 'Safe'
    
    def detect(self, text):
        """Main detection function"""
        # Process language
        lang_result = self.lang_processor.process_multilingual_text(text)
        detected_lang = lang_result['detected_language']
        english_text = lang_result['english_text']
        
        # Get ML prediction (on English text)
        ml_result = self.model.predict(english_text)
        
        # Extract patterns
        urls = self.extract_urls(text)
        phones = self.extract_phone_numbers(text)
        
        # Find keywords (in original language)
        keywords = self.find_keywords(text, detected_lang)
        
        # Also check English text for keywords
        if detected_lang != 'en':
            english_keywords = self.find_keywords(english_text, 'en')
            # Merge keywords
            for key in keywords:
                keywords[key].extend(english_keywords[key])
        
        # Calculate risk score
        risk_score = self.calculate_risk_score(ml_result, keywords, urls, phones)
        
        # Classify risk
        risk_level = self.classify_risk(risk_score)
        
        # Prepare result
        result = {
            'risk_level': risk_level,
            'risk_score': round(risk_score, 3),
            'confidence': round(ml_result['confidence'], 3),
            'ml_prediction': ml_result['prediction'],
            'detected_language': detected_lang,
            'language_name': lang_result['language_name'],
            'was_translated': lang_result['was_translated'],
            'keywords_found': {
                'high_risk': list(set(keywords['high_risk'])),
                'suspicious': list(set(keywords['suspicious'])),
                'legitimate': list(set(keywords['legitimate']))
            },
            'urls_found': urls,
            'phones_found': phones,
            'explanation': self.generate_explanation(risk_level, keywords, urls, phones)
        }
        
        return result
    
    def generate_explanation(self, risk_level, keywords, urls, phones):
        """Generate human-readable explanation"""
        explanations = []
        
        if risk_level == 'High-Risk':
            explanations.append("⚠️ This message shows strong indicators of a scam.")
        elif risk_level == 'Suspicious':
            explanations.append("⚡ This message contains suspicious elements.")
        else:
            explanations.append("✓ This message appears to be safe.")
        
        if keywords['high_risk']:
            explanations.append(f"Contains high-risk keywords: {', '.join(keywords['high_risk'][:3])}")
        
        if keywords['suspicious']:
            explanations.append(f"Contains suspicious keywords: {', '.join(keywords['suspicious'][:3])}")
        
        if urls:
            explanations.append(f"Contains {len(urls)} URL(s) - verify before clicking")
        
        if phones:
            explanations.append(f"Contains {len(phones)} phone number(s) - be cautious")
        
        if keywords['legitimate']:
            explanations.append(f"Contains legitimate indicators: {', '.join(keywords['legitimate'][:2])}")
        
        return ' | '.join(explanations)


def detect_sms(text):
    """Convenience function for SMS detection"""
    detector = SMSDetector()
    return detector.detect(text)
