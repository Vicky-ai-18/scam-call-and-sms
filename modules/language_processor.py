from langdetect import detect, DetectorFactory
from googletrans import Translator
import re

# Set seed for consistent language detection
DetectorFactory.seed = 0


class LanguageProcessor:
    """Handle multilingual text processing"""
    
    def __init__(self):
        self.translator = Translator()
        self.supported_languages = {
            'en': 'English',
            'hi': 'Hindi',
            'ta': 'Tamil'
        }
    
    def detect_language(self, text):
        """Detect language of text"""
        try:
            lang_code = detect(text)
            
            # Map to supported languages
            if lang_code in self.supported_languages:
                return lang_code
            else:
                # Default to English for unsupported languages
                return 'en'
        except:
            # If detection fails, default to English
            return 'en'
    
    def translate_to_english(self, text, source_lang=None):
        """Translate text to English"""
        try:
            # Detect language if not provided
            if source_lang is None:
                source_lang = self.detect_language(text)
            
            # If already English, return as is
            if source_lang == 'en':
                return text
            
            # Translate to English
            translation = self.translator.translate(text, src=source_lang, dest='en')
            return translation.text
        except Exception as e:
            print(f"Translation error: {e}")
            # Return original text if translation fails
            return text
    
    def process_multilingual_text(self, text):
        """Process text: detect language and translate if needed"""
        detected_lang = self.detect_language(text)
        
        # Translate to English for analysis
        english_text = self.translate_to_english(text, detected_lang)
        
        return {
            'original_text': text,
            'detected_language': detected_lang,
            'language_name': self.supported_languages.get(detected_lang, 'Unknown'),
            'english_text': english_text,
            'was_translated': detected_lang != 'en'
        }
    
    def clean_text(self, text):
        """Clean and normalize text"""
        # Remove extra whitespace
        text = ' '.join(text.split())
        
        # Remove multiple punctuation
        text = re.sub(r'[!]{2,}', '!', text)
        text = re.sub(r'[?]{2,}', '?', text)
        
        return text.strip()


# Convenience functions
def detect_language(text):
    """Quick language detection"""
    processor = LanguageProcessor()
    return processor.detect_language(text)


def translate_to_english(text):
    """Quick translation to English"""
    processor = LanguageProcessor()
    return processor.translate_to_english(text)
