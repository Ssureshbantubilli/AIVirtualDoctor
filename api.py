#!/usr/bin/env python3
"""
Flask API backend for Virtual Doctor Web Application
Exposes the Virtual Doctor modules via REST APIs
"""
import sys
import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

load_dotenv()

from config import APP_NAME, APP_VERSION, OPENAI_API_KEY
from modules.conversation_engine import ConversationEngine
from modules.voice_conversation_engine import VoiceConversationEngine
from modules.diabetes_care import DiabetesCareModule, DiabetesProfile, DiabetesType, GlucoseControlLevel
from modules.nutrition_advisor import NutritionAdvisor, NutritionProfile
from modules.prescription_analyzer import PrescriptionAnalyzer
from modules.doctor_recommender import DoctorRecommender

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Store consultation sessions in memory (in production, use proper session management)
consultation_sessions = {}

# ─────────────────────────────────────────────
# Health Check Endpoint
# ─────────────────────────────────────────────
@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'application': APP_NAME,
        'version': APP_VERSION,
        'api_configured': bool(OPENAI_API_KEY)
    }), 200


# ─────────────────────────────────────────────
# Consultation Endpoints
# ─────────────────────────────────────────────
@app.route('/api/consultation/start', methods=['POST'])
def start_consultation():
    """Start a new consultation session."""
    if not OPENAI_API_KEY:
        return jsonify({'error': 'OpenAI API key not configured'}), 400

    try:
        data = request.json
        patient_info = data.get('patient_info', {})
        session_id = data.get('session_id', 'default')

        engine = ConversationEngine()
        greeting = engine.start_consultation(patient_info if patient_info else None)

        consultation_sessions[session_id] = engine

        return jsonify({
            'session_id': session_id,
            'message': greeting,
            'status': 'success'
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/consultation/chat', methods=['POST'])
def consultation_chat():
    """Send a message during consultation."""
    try:
        data = request.json
        session_id = data.get('session_id', 'default')
        message = data.get('message', '')

        if session_id not in consultation_sessions:
            return jsonify({'error': 'Session not found'}), 404

        engine = consultation_sessions[session_id]
        response = engine.chat(message)

        return jsonify({
            'message': response,
            'status': 'success'
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/consultation/summary', methods=['GET'])
def consultation_summary():
    """Get consultation summary."""
    try:
        session_id = request.args.get('session_id', 'default')

        if session_id not in consultation_sessions:
            return jsonify({'error': 'Session not found'}), 404

        engine = consultation_sessions[session_id]
        summary = engine.get_summary()

        return jsonify({
            'summary': summary,
            'status': 'success'
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ─────────────────────────────────────────────
# Diabetes Care Endpoints
# ─────────────────────────────────────────────
@app.route('/api/diabetes/profile', methods=['POST'])
def diabetes_profile():
    """Create and assess diabetes profile."""
    try:
        data = request.json

        profile = DiabetesProfile(
            patient_name=data.get('name', ''),
            age=int(data.get('age', 0)),
            gender=data.get('gender', ''),
            diabetes_type=DiabetesType[data.get('diabetes_type', 'TYPE_2').upper()],
            fasting_glucose=float(data.get('fasting_glucose', 0)),
            postprandial_glucose=float(data.get('postprandial_glucose', 0)),
            hba1c=float(data.get('hba1c', 0)),
            medications=data.get('medications', '').split(','),
            comorbidities=data.get('comorbidities', '').split(',')
        )

        module = DiabetesCareModule()
        assessment = module.assess_patient(profile)

        return jsonify({
            'assessment': assessment,
            'status': 'success'
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ─────────────────────────────────────────────
# Nutrition Advisory Endpoints
# ─────────────────────────────────────────────
@app.route('/api/nutrition/advice', methods=['POST'])
def nutrition_advice():
    """Get nutrition advice based on profile."""
    try:
        data = request.json

        # Parse health conditions and preferences
        health_conditions = data.get('health_conditions', '')
        if isinstance(health_conditions, str):
            health_conditions = [h.strip() for h in health_conditions.split(',') if h.strip()]
        
        allergies = data.get('allergies', [])
        if isinstance(allergies, str):
            allergies = [a.strip() for a in allergies.split(',') if a.strip()]

        profile = NutritionProfile(
            age=int(data.get('age', 0)),
            gender=data.get('gender', ''),
            weight_kg=float(data.get('weight_kg', 0)),
            height_cm=float(data.get('height_cm', 0)),
            diet_type=data.get('dietary_preference', 'Mixed'),
            activity_level=data.get('activity_level', 'Sedentary'),
            region=data.get('region', 'North India'),
            diabetes_type=data.get('diabetes_type', 'Type 2'),
            allergies=allergies
        )

        advisor = NutritionAdvisor()
        advice = advisor.get_nutrition_summary(profile)

        return jsonify({
            'advice': advice,
            'status': 'success'
        }), 200
    except Exception as e:
        return jsonify({'error': str(e), 'details': str(type(e).__name__)}), 500


# ─────────────────────────────────────────────
# Prescription Analysis Endpoints
# ─────────────────────────────────────────────
@app.route('/api/prescription/analyze', methods=['POST'])
def analyze_prescription():
    """Analyze a prescription."""
    if not OPENAI_API_KEY:
        return jsonify({'error': 'OpenAI API key not configured'}), 400

    try:
        data = request.json
        prescription_text = data.get('prescription_text', '')

        analyzer = PrescriptionAnalyzer()
        analysis = analyzer.analyze(prescription_text)

        return jsonify({
            'analysis': analysis,
            'status': 'success'
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ─────────────────────────────────────────────
# Voice Conversation Endpoints (Multi-Language)
# ─────────────────────────────────────────────
voice_sessions = {}

@app.route('/api/voice/languages', methods=['GET'])
def get_languages():
    """Get available languages for voice consultation."""
    try:
        engine = VoiceConversationEngine()
        languages = engine.get_available_languages()
        return jsonify({
            'languages': languages,
            'status': 'success'
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/voice/consultation/start', methods=['POST'])
def start_voice_consultation():
    """Start a new voice-enabled consultation session."""
    if not OPENAI_API_KEY:
        return jsonify({'error': 'OpenAI API key not configured'}), 400

    try:
        data = request.json
        patient_info = data.get('patient_info', {})
        language = data.get('language', 'english')
        session_id = data.get('session_id', f'voice-{int(__import__("time").time())}')
        use_voice = data.get('use_voice', False)

        engine = VoiceConversationEngine(language=language)
        greeting = engine.start_consultation(patient_info if patient_info else None, use_voice=use_voice)

        voice_sessions[session_id] = engine

        response = {
            'session_id': session_id,
            'language': language,
            'status': 'success'
        }
        
        if use_voice and isinstance(greeting, dict):
            response['message'] = greeting['text']
            response['audio_url'] = f'/api/voice/audio/{session_id}/greeting'
        else:
            response['message'] = greeting if isinstance(greeting, str) else greeting.get('text', '')

        return jsonify(response), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/voice/consultation/chat', methods=['POST'])
def voice_chat():
    """Send a message during voice consultation."""
    try:
        data = request.json
        session_id = data.get('session_id')
        message = data.get('message', '')
        use_voice = data.get('use_voice', False)

        if session_id not in voice_sessions:
            return jsonify({'error': 'Session not found'}), 404

        engine = voice_sessions[session_id]
        
        if use_voice:
            response = engine.chat_with_voice(message)
            return jsonify({
                'message': response['text'],
                'language': response['language'],
                'audio_url': f'/api/voice/audio/{session_id}/response',
                'status': 'success'
            }), 200
        else:
            response = engine.chat(message)
            return jsonify({
                'message': response['text'],
                'language': response['language'],
                'status': 'success'
            }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/voice/consultation/change-language', methods=['POST'])
def change_language():
    """Change the language of an ongoing consultation."""
    try:
        data = request.json
        session_id = data.get('session_id')
        language = data.get('language', 'english')

        if session_id not in voice_sessions:
            return jsonify({'error': 'Session not found'}), 404

        engine = voice_sessions[session_id]
        success = engine.set_language(language)

        if success:
            return jsonify({
                'message': f'Language changed to {language}',
                'status': 'success'
            }), 200
        else:
            return jsonify({
                'error': f'Language {language} not supported',
                'status': 'failed'
            }), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/voice/consultation/summary', methods=['GET'])
def voice_summary():
    """Get voice consultation summary."""
    try:
        session_id = request.args.get('session_id')
        language = request.args.get('language', None)

        if session_id not in voice_sessions:
            return jsonify({'error': 'Session not found'}), 404

        engine = voice_sessions[session_id]
        summary = engine.get_summary(language)

        return jsonify({
            'summary': summary,
            'status': 'success'
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ─────────────────────────────────────────────
# Doctor Recommendation Endpoints
# ─────────────────────────────────────────────
@app.route('/api/doctors/find', methods=['POST'])
def find_doctors():
    """Find doctors based on specialty and location."""
    try:
        data = request.json
        city = data.get('city', '')
        specialty = data.get('specialty', '')

        recommender = DoctorRecommender()
        doctors = recommender.find_doctors(city, specialty)

        return jsonify({
            'doctors': doctors,
            'status': 'success'
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ─────────────────────────────────────────────
# Error Handlers
# ─────────────────────────────────────────────
@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Endpoint not found'}), 404


@app.errorhandler(500)
def server_error(error):
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
