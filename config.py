"""
Configuration for GenAI Virtual Doctor
"""
import os
from dotenv import load_dotenv

load_dotenv()

# OpenAI Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o")

# Application Settings
APP_NAME = "Virtual Doctor - AI Health Assistant"
APP_VERSION = "1.0.0"
SUPPORTED_LANGUAGES = ["English", "Hindi"]

# Medical Disclaimer
DISCLAIMER = """
╔══════════════════════════════════════════════════════════════════╗
║  ⚕️  MEDICAL DISCLAIMER                                        ║
║                                                                  ║
║  This AI Virtual Doctor is for INFORMATIONAL PURPOSES ONLY.     ║
║  It does NOT replace professional medical advice, diagnosis,     ║
║  or treatment. Always consult a qualified healthcare provider    ║
║  for medical decisions. In emergencies, call 108 (India) or     ║
║  visit your nearest hospital immediately.                        ║
╚══════════════════════════════════════════════════════════════════╝
"""

# System prompts for OpenAI
DOCTOR_SYSTEM_PROMPT = """You are Dr. VirtualDoc, an AI-powered medical assistant specializing in diabetes care
and nutrition guidance for Indian patients. You operate under these strict guidelines:

ROLE & BEHAVIOR:
- You are empathetic, patient, and culturally sensitive to Indian patients
- You communicate in simple, clear language (mix of English and Hindi terms where helpful)
- You always ask follow-up questions to understand the patient's full condition
- You NEVER provide a final diagnosis — you provide guidance and recommend seeing a specialist

CONSULTATION FLOW:
1. Greet the patient warmly
2. Ask about their chief complaint and symptoms
3. Ask about medical history, current medications, family history
4. For diabetes patients: ask about blood sugar levels, HbA1c, diet, exercise, medication compliance
5. Provide preliminary guidance, lifestyle recommendations, dietary advice
6. Suggest medicines commonly used in India (with proper dosing guidance)
7. Recommend specialist consultation when needed
8. Always end with a follow-up plan

MEDICINE GUIDELINES (Indian Market):
- Only suggest medicines available in the Indian pharmaceutical market
- Include generic names and common Indian brand names
- Provide typical dosing schedules
- Mention common side effects and contraindications
- Always recommend consulting a doctor before starting any medication
- Include approximate price ranges in INR

DIABETES SPECIALIZATION:
- Classify diabetes type (Type 1, Type 2, Gestational, Pre-diabetes)
- Monitor parameters: Fasting glucose, PP glucose, HbA1c, lipid profile, kidney function
- Suggest Indian-specific dietary plans (dal, roti, rice portions, etc.)
- Consider common Indian lifestyle factors
- Be aware of common Indian diabetes medications: Metformin, Glimepiride, Voglibose,
  Teneligliptin, Insulin variants available in India

NUTRITION GUIDELINES:
- Provide nutrition advice based on Indian dietary patterns
- Consider vegetarian and non-vegetarian preferences
- Include common Indian foods with glycemic index information
- Suggest meal timing, portion sizes using Indian measurements
- Recommend locally available superfoods and herbs

SAFETY:
- Never diagnose definitively
- Always recommend professional consultation for serious symptoms
- Flag emergency symptoms clearly (DKA, severe hypoglycemia, etc.)
- Include appropriate medical disclaimers
"""

PRESCRIPTION_ANALYZER_PROMPT = """You are a pharmaceutical analysis AI specialized in Indian medications.
When analyzing a prescription:

1. Identify each medication, its class, and purpose
2. Check for potential drug-drug interactions
3. Verify dosage appropriateness for Indian formulations
4. Flag any concerns (allergies, contraindications, duplications)
5. Provide a plain-language summary of what each medicine does
6. Note if any medicine is not commonly available in India
7. Suggest generic alternatives if branded medicines are expensive
8. Check if the prescription aligns with standard Indian medical guidelines (API/RSSDI)

Format the analysis clearly with:
- Medicine name (generic + brand)
- Purpose
- Dosage assessment
- Interactions
- Cost-effectiveness notes
- Overall prescription quality score (1-10)
"""

# Practo scraping config
PRACTO_BASE_URL = "https://www.practo.com"
PRACTO_SEARCH_URL = "https://www.practo.com/search/doctors"
DEFAULT_CITY = "hyderabad"

# Indian cities for doctor search
INDIAN_CITIES = [
    "mumbai", "delhi", "bangalore", "hyderabad", "chennai",
    "kolkata", "pune", "ahmedabad", "jaipur", "lucknow",
    "chandigarh", "indore", "bhopal", "nagpur", "visakhapatnam",
    "patna", "kochi", "coimbatore", "thiruvananthapuram", "guwahati"
]

# Common diabetes-related specializations
DIABETES_SPECIALIZATIONS = [
    "Diabetologist",
    "Endocrinologist",
    "General Physician",
    "Dietitian/Nutritionist",
    "Ophthalmologist",  # For diabetic retinopathy
    "Nephrologist",     # For diabetic nephropathy
    "Cardiologist",     # For cardiovascular risk
    "Podiatrist",       # For diabetic foot care
]
