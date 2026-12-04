try:
    import whisper
    WHISPER_AVAILABLE = True
except ImportError:
    WHISPER_AVAILABLE = False
    print("Warning: Whisper not installed. Audio transcription will not be available.")
    print("To enable audio features, install with: pip install openai-whisper")

import os
from modules.sms_detector import SMSDetector


class CallDetector:
    """Call scam detection using speech-to-text and NLP"""
    
    def __init__(self, model_name='base'):
        """Initialize Whisper model for speech recognition"""
        self.model_name = model_name
        self.whisper_model = None
        self.sms_detector = SMSDetector()
    
    def load_whisper_model(self):
        """Load Whisper model (lazy loading)"""
        if not WHISPER_AVAILABLE:
            raise ImportError("Whisper is not installed. Install with: pip install openai-whisper")
        
        if self.whisper_model is None:
            print(f"Loading Whisper {self.model_name} model...")
            self.whisper_model = whisper.load_model(self.model_name)
            print("Whisper model loaded successfully!")
    
    def transcribe_audio(self, audio_path):
        """Transcribe audio file to text"""
        # Load model if not already loaded
        self.load_whisper_model()
        
        # Check if file exists
        if not os.path.exists(audio_path):
            raise FileNotFoundError(f"Audio file not found: {audio_path}")
        
        print(f"Transcribing audio: {audio_path}")
        
        # Transcribe
        result = self.whisper_model.transcribe(audio_path)
        
        transcript = result['text']
        detected_language = result.get('language', 'unknown')
        
        return {
            'transcript': transcript,
            'language': detected_language
        }
    
    def detect_from_audio(self, audio_path):
        """Detect scam from audio file"""
        # Transcribe audio
        transcription = self.transcribe_audio(audio_path)
        transcript = transcription['transcript']
        
        # Detect scam using SMS detector
        detection_result = self.sms_detector.detect(transcript)
        
        # Add transcription info
        detection_result['transcript'] = transcript
        detection_result['audio_language'] = transcription['language']
        
        return detection_result
    
    def detect_from_text(self, text):
        """Detect scam from call transcript text"""
        # Use SMS detector on transcript
        return self.sms_detector.detect(text)


def detect_call_audio(audio_path):
    """Convenience function for call detection from audio"""
    detector = CallDetector()
    return detector.detect_from_audio(audio_path)


def detect_call_text(text):
    """Convenience function for call detection from transcript"""
    detector = CallDetector()
    return detector.detect_from_text(text)
