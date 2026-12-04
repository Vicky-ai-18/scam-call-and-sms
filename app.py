from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, session
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.utils import secure_filename
import os
import json
from datetime import datetime
import sys

# Auto-install/setup FFmpeg for Whisper
try:
    import static_ffmpeg
    static_ffmpeg.add_paths()
    print("✓ FFmpeg initialized successfully")
except ImportError:
    print("Warning: static-ffmpeg not installed. Audio features may fail if ffmpeg is not in PATH.")

from config import Config
from database.models import db, User, ScanHistory
from modules.sms_detector import SMSDetector
from modules.call_detector import CallDetector
from modules.awareness import AwarenessModule

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)

# Initialize database
db.init_app(app)

# Initialize Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Initialize detectors
sms_detector = None
call_detector = None
awareness_module = AwarenessModule()


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


def init_detectors():
    """Initialize detection modules"""
    global sms_detector, call_detector
    try:
        sms_detector = SMSDetector()
        call_detector = CallDetector(model_name=Config.WHISPER_MODEL)
        print("✓ Detectors initialized successfully")
    except Exception as e:
        print(f"Warning: Could not initialize detectors: {e}")
        print("Please train the model first by running: python modules/ml_model.py")


@app.route('/')
def index():
    """Landing page"""
    return render_template('index.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration"""
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        
        # Check if user exists
        if User.query.filter_by(username=username).first():
            flash('Username already exists', 'error')
            return redirect(url_for('register'))
        
        if User.query.filter_by(email=email).first():
            flash('Email already registered', 'error')
            return redirect(url_for('register'))
        
        # Create new user
        user = User(username=username, email=email)
        user.set_password(password)
        
        db.session.add(user)
        db.session.commit()
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('login.html', mode='register')


@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            login_user(user)
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html', mode='login')


@app.route('/logout')
@login_required
def logout():
    """User logout"""
    logout_user()
    flash('Logged out successfully', 'success')
    return redirect(url_for('index'))


@app.route('/dashboard')
@login_required
def dashboard():
    """User dashboard"""
    # Get user's scan history
    scans = ScanHistory.query.filter_by(user_id=current_user.id).order_by(ScanHistory.timestamp.desc()).limit(20).all()
    
    # Calculate statistics
    total_scans = ScanHistory.query.filter_by(user_id=current_user.id).count()
    scams_detected = ScanHistory.query.filter_by(user_id=current_user.id, result='High-Risk').count()
    suspicious_count = ScanHistory.query.filter_by(user_id=current_user.id, result='Suspicious').count()
    safe_count = ScanHistory.query.filter_by(user_id=current_user.id, result='Safe').count()
    
    stats = {
        'total_scans': total_scans,
        'scams_detected': scams_detected,
        'suspicious': suspicious_count,
        'safe': safe_count
    }
    
    return render_template('dashboard.html', scans=scans, stats=stats)


@app.route('/sms-detect')
@login_required
def sms_detect():
    """SMS detection page"""
    return render_template('sms_detect.html')


@app.route('/call-detect')
@login_required
def call_detect():
    """Call detection page"""
    return render_template('call_detect.html')


@app.route('/awareness')
def awareness():
    """Awareness hub"""
    tips = awareness_module.get_random_tips(count=10)
    news = awareness_module.get_scam_news()
    return render_template('awareness.html', tips=tips, news=news)


# API Endpoints

@app.route('/api/detect-sms', methods=['POST'])
@login_required
def api_detect_sms():
    """API endpoint for SMS detection"""
    try:
        data = request.get_json()
        message = data.get('message', '').strip()
        
        if not message:
            return jsonify({'error': 'No message provided'}), 400
        
        # Detect scam
        result = sms_detector.detect(message)
        
        # Save to history
        scan = ScanHistory(
            user_id=current_user.id,
            scan_type='SMS',
            content=message[:500],  # Limit stored content
            result=result['risk_level'],
            risk_score=result['risk_score'],
            confidence=result['confidence'],
            detected_language=result['detected_language'],
            keywords_found=json.dumps(result['keywords_found'])
        )
        db.session.add(scan)
        db.session.commit()
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/detect-call-text', methods=['POST'])
@login_required
def api_detect_call_text():
    """API endpoint for call detection from text"""
    try:
        data = request.get_json()
        transcript = data.get('transcript', '').strip()
        
        if not transcript:
            return jsonify({'error': 'No transcript provided'}), 400
        
        # Detect scam
        result = call_detector.detect_from_text(transcript)
        
        # Save to history
        scan = ScanHistory(
            user_id=current_user.id,
            scan_type='Call',
            content=transcript[:500],
            result=result['risk_level'],
            risk_score=result['risk_score'],
            confidence=result['confidence'],
            detected_language=result['detected_language'],
            keywords_found=json.dumps(result['keywords_found'])
        )
        db.session.add(scan)
        db.session.commit()
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/detect-call-audio', methods=['POST'])
@login_required
def api_detect_call_audio():
    """API endpoint for call detection from audio"""
    try:
        if 'audio' not in request.files:
            return jsonify({'error': 'No audio file provided'}), 400
        
        audio_file = request.files['audio']
        
        if audio_file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Save audio file
        filename = secure_filename(audio_file.filename)
        filepath = os.path.join(Config.UPLOAD_FOLDER, filename)
        audio_file.save(filepath)
        
        # Detect scam
        result = call_detector.detect_from_audio(filepath)
        
        # Save to history
        scan = ScanHistory(
            user_id=current_user.id,
            scan_type='Call',
            content=result.get('transcript', '')[:500],
            result=result['risk_level'],
            risk_score=result['risk_score'],
            confidence=result['confidence'],
            detected_language=result['detected_language'],
            keywords_found=json.dumps(result['keywords_found'])
        )
        db.session.add(scan)
        db.session.commit()
        
        # Clean up audio file
        try:
            os.remove(filepath)
        except:
            pass
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/quiz', methods=['GET'])
def api_quiz():
    """Get quiz questions"""
    quiz = awareness_module.get_quiz(count=5)
    # Remove correct answers from response
    for q in quiz:
        q.pop('correct', None)
        q.pop('explanation', None)
    return jsonify(quiz)


@app.route('/api/quiz/check', methods=['POST'])
def api_quiz_check():
    """Check quiz answer"""
    data = request.get_json()
    question_index = data.get('question_index')
    selected_option = data.get('selected_option')
    
    result = awareness_module.check_quiz_answer(question_index, selected_option)
    return jsonify(result)


@app.route('/api/stats', methods=['GET'])
@login_required
def api_stats():
    """Get user statistics"""
    # Get scans by date (last 7 days)
    from sqlalchemy import func
    from datetime import timedelta
    
    today = datetime.utcnow().date()
    week_ago = today - timedelta(days=7)
    
    daily_scans = db.session.query(
        func.date(ScanHistory.timestamp).label('date'),
        func.count(ScanHistory.id).label('count')
    ).filter(
        ScanHistory.user_id == current_user.id,
        func.date(ScanHistory.timestamp) >= week_ago
    ).group_by(func.date(ScanHistory.timestamp)).all()
    
    return jsonify({
        'daily_scans': [{'date': str(d.date), 'count': d.count} for d in daily_scans]
    })


def create_database():
    """Create database tables"""
    with app.app_context():
        db.create_all()
        print("✓ Database tables created successfully")


if __name__ == '__main__':
    # Create database
    create_database()
    
    # Initialize detectors
    init_detectors()
    
    # Run app
    print("\n" + "="*50)
    print("🚀 Starting Scam Detection System")
    print("="*50)
    print(f"Access the application at: http://localhost:5000")
    print("="*50 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
