"""
Voice-Enabled Conversation Engine with Multi-Language Support
Supports voice input/output in English, Hindi, and Telugu
"""
import json
from openai import OpenAI
from config import OPENAI_API_KEY, OPENAI_MODEL, DOCTOR_SYSTEM_PROMPT


class VoiceConversationEngine:
    """Manages AI-powered medical conversations with voice and multi-language support."""

    SUPPORTED_LANGUAGES = {
        'english': {'code': 'en', 'name': 'English', 'voice': 'alloy'},
        'hindi': {'code': 'hi', 'name': 'हिंदी', 'voice': 'nova'},
        'telugu': {'code': 'te', 'name': 'తెలుగు', 'voice': 'shimmer'}
    }

    def __init__(self, language: str = 'english'):
        if not OPENAI_API_KEY:
            raise ValueError("OpenAI API key not found. Set OPENAI_API_KEY in your .env file.")
        
        self.client = OpenAI(api_key=OPENAI_API_KEY)
        self.model = OPENAI_MODEL
        self.language = language.lower()
        
        if self.language not in self.SUPPORTED_LANGUAGES:
            self.language = 'english'
        
        self.conversation_history = []
        self.patient_profile = {}
        self.voice = self.SUPPORTED_LANGUAGES[self.language]['voice']

    def start_consultation(self, patient_info: dict = None, use_voice: bool = False):
        """Initialize a new consultation session."""
        self.conversation_history = [
            {"role": "system", "content": self._build_system_prompt()}
        ]
        
        if patient_info:
            self.patient_profile = patient_info
            context = self._build_patient_context(patient_info)
            self.conversation_history.append(
                {"role": "system", "content": f"Patient Profile:\n{context}"}
            )

        greeting = self._get_response(
            "Please greet the patient and begin the consultation in their preferred language. "
            f"Language: {self.SUPPORTED_LANGUAGES[self.language]['name']}. "
            "Start by introducing yourself and asking about their chief complaint."
        )
        
        if use_voice:
            return {
                'text': greeting,
                'audio': self.text_to_speech(greeting)
            }
        return greeting

    def chat(self, user_message: str, is_voice: bool = False, audio_data: bytes = None) -> dict:
        """Send a message and get a response from the AI doctor."""
        # If audio input is provided, convert to text first
        if is_voice and audio_data:
            user_message = self.speech_to_text(audio_data)

        self.conversation_history.append({"role": "user", "content": user_message})
        response = self._get_response(user_message)
        
        result = {
            'text': response,
            'language': self.SUPPORTED_LANGUAGES[self.language]['name'],
            'language_code': self.SUPPORTED_LANGUAGES[self.language]['code']
        }
        
        return result

    def chat_with_voice(self, user_message: str) -> dict:
        """Chat and return both text and voice response."""
        response_text = self.chat(user_message)['text']
        
        return {
            'text': response_text,
            'audio': self.text_to_speech(response_text),
            'language': self.SUPPORTED_LANGUAGES[self.language]['name']
        }

    def text_to_speech(self, text: str) -> bytes:
        """Convert text response to speech using OpenAI TTS."""
        try:
            response = self.client.audio.speech.create(
                model="tts-1",
                voice=self.voice,
                input=text[:4096]  # TTS has token limit
            )
            return response.content
        except Exception as e:
            print(f"Error generating speech: {str(e)}")
            return None

    def speech_to_text(self, audio_data: bytes) -> str:
        """Convert speech to text using OpenAI Whisper."""
        try:
            # Save audio data to temporary file
            import tempfile
            with tempfile.NamedTemporaryFile(delete=False, suffix='.wav') as temp_file:
                temp_file.write(audio_data)
                temp_file_path = temp_file.name
            
            # Transcribe using Whisper
            with open(temp_file_path, 'rb') as audio_file:
                transcript = self.client.audio.transcriptions.create(
                    model="whisper-1",
                    file=audio_file,
                    language=self.SUPPORTED_LANGUAGES[self.language]['code']
                )
            
            # Clean up temp file
            import os
            os.remove(temp_file_path)
            
            return transcript.text
        except Exception as e:
            print(f"Error transcribing audio: {str(e)}")
            return ""

    def set_language(self, language: str):
        """Change consultation language."""
        if language.lower() in self.SUPPORTED_LANGUAGES:
            self.language = language.lower()
            self.voice = self.SUPPORTED_LANGUAGES[self.language]['voice']
            return True
        return False

    def get_available_languages(self) -> dict:
        """Get list of available languages."""
        return self.SUPPORTED_LANGUAGES

    def _build_system_prompt(self) -> str:
        """Build language-specific system prompt."""
        lang_code = self.SUPPORTED_LANGUAGES[self.language]['code']
        lang_name = self.SUPPORTED_LANGUAGES[self.language]['name']
        
        base_prompt = f"""You are Dr. VirtualDoc, an AI-powered medical assistant specializing in diabetes care
and nutrition guidance for Indian patients. You will respond in {lang_name} ({lang_code}).

ROLE & BEHAVIOR:
- You are empathetic, patient, and culturally sensitive to Indian patients
- You communicate in clear, simple {lang_name} language
- You always ask follow-up questions to understand the patient's full condition
- You NEVER provide a final diagnosis — you provide guidance and recommend seeing a specialist

CONSULTATION FLOW:
1. Greet the patient warmly in {lang_name}
2. Ask about their chief complaint and symptoms
3. Ask about medical history, current medications, family history
4. For diabetes patients: ask about blood sugar levels, HbA1c, diet, exercise, medication compliance
5. Provide preliminary guidance, lifestyle recommendations, dietary advice
6. Suggest medicines commonly used in India (with proper dosing guidance)
7. Recommend specialist consultation when needed
8. Always end with a follow-up plan

IMPORTANT:
- Respond ONLY in {lang_name}, even if patient writes in English
- Use simple, patient-friendly language
- Include Indian medical terminology where appropriate
- Suggest Indian foods, Ayurvedic practices when relevant
"""
        return base_prompt

    def _build_patient_context(self, patient_info: dict) -> str:
        """Build patient context string."""
        context = "Patient Information:\n"
        for key, value in patient_info.items():
            if value:
                context += f"- {key}: {value}\n"
        return context

    def _get_response(self, message: str) -> str:
        """Get response from OpenAI model."""
        self.conversation_history.append({"role": "user", "content": message})
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=self.conversation_history,
                temperature=0.7,
                max_tokens=2000
            )
            assistant_message = response.choices[0].message.content
            self.conversation_history.append({"role": "assistant", "content": assistant_message})
            return assistant_message
        except Exception as e:
            error_msg = f"Error: {str(e)}"
            return error_msg

    def get_summary(self, language: str = None) -> str:
        """Get consultation summary in specified or current language."""
        if language:
            self.set_language(language)
        
        summary_prompt = f"""Based on the consultation so far, provide a brief summary in 
{self.SUPPORTED_LANGUAGES[self.language]['name']} including:
1. Chief complaints discussed
2. Key findings
3. Recommendations provided
4. Follow-up actions needed

Keep it concise and patient-friendly."""
        
        messages = self.conversation_history + [
            {"role": "user", "content": summary_prompt}
        ]
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.5,
                max_tokens=800
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error generating summary: {str(e)}"
