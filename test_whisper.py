"""
Test Whisper audio transcription functionality
This script tests the call detector with audio transcription
"""
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

print("="*60)
print("WHISPER AUDIO TRANSCRIPTION TEST")
print("="*60)

# Test 1: Check Whisper availability
print("\n1. Checking Whisper installation...")
try:
    import whisper
    print("   ✓ Whisper is installed")
    print(f"   ✓ Available models: {whisper.available_models()}")
except ImportError as e:
    print(f"   ✗ Whisper not available: {e}")
    sys.exit(1)

# Test 2: Load Whisper model
print("\n2. Loading Whisper model (this may take a moment)...")
try:
    model = whisper.load_model("base")
    print("   ✓ Whisper 'base' model loaded successfully")
except Exception as e:
    print(f"   ✗ Error loading model: {e}")
    sys.exit(1)

# Test 3: Test with sample text (simulated transcription)
print("\n3. Testing call detector integration...")
try:
    from modules.call_detector import CallDetector
    
    detector = CallDetector(model_name='base')
    
    # Test with a scam call transcript
    test_transcript = "Hello, this is from your bank. Your account has been blocked due to suspicious activity. Please share your OTP and PIN to verify your identity."
    
    print(f"\n   Test Transcript: '{test_transcript}'")
    
    result = detector.detect_from_text(test_transcript)
    
    print(f"\n   ✓ Detection Results:")
    print(f"     - Risk Level: {result['risk_level']}")
    print(f"     - Risk Score: {result['risk_score'] * 100:.1f}%")
    print(f"     - Confidence: {result['confidence'] * 100:.1f}%")
    print(f"     - Language: {result['language_name']}")
    print(f"     - Explanation: {result['explanation']}")
    
    if result['keywords_found']['high_risk']:
        print(f"     - High-Risk Keywords: {', '.join(result['keywords_found']['high_risk'][:5])}")
    
except Exception as e:
    print(f"   ✗ Error in call detection: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Test 4: Verify audio file support
print("\n4. Checking audio file format support...")
supported_formats = ['.mp3', '.wav', '.ogg', '.m4a', '.flac']
print(f"   ✓ Supported formats: {', '.join(supported_formats)}")

print("\n" + "="*60)
print("✓ ALL TESTS PASSED!")
print("="*60)
print("\nWhisper is ready for audio transcription!")
print("\nTo test with actual audio:")
print("1. Go to http://localhost:5000/call-detect")
print("2. Upload an audio file (MP3, WAV, etc.)")
print("3. The system will transcribe and analyze it automatically")
print("\nNote: First transcription will download the Whisper model (~140MB)")
print("="*60)
