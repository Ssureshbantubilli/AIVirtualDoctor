"""
OpenAI-powered Conversation Engine for Virtual Doctor
Handles patient interactions using GPT models with medical system prompts.
"""
import json
from openai import OpenAI
from config import OPENAI_API_KEY, OPENAI_MODEL, DOCTOR_SYSTEM_PROMPT, PRESCRIPTION_ANALYZER_PROMPT


class ConversationEngine:
    """Manages AI-powered medical conversations with patients."""

    def __init__(self):
        if not OPENAI_API_KEY:
            raise ValueError(
                "OpenAI API key not found. Set OPENAI_API_KEY in your .env file."
            )
        self.client = OpenAI(api_key=OPENAI_API_KEY)
        self.model = OPENAI_MODEL
        self.conversation_history = []
        self.patient_profile = {}

    def start_consultation(self, patient_info: dict = None):
        """Initialize a new consultation session."""
        self.conversation_history = [
            {"role": "system", "content": DOCTOR_SYSTEM_PROMPT}
        ]
        if patient_info:
            self.patient_profile = patient_info
            context = self._build_patient_context(patient_info)
            self.conversation_history.append(
                {"role": "system", "content": f"Patient Profile:\n{context}"}
            )

        # Get initial greeting
        return self._get_response(
            "Please greet the patient and begin the consultation. "
            "Start by introducing yourself and asking about their chief complaint."
        )

    def chat(self, user_message: str) -> str:
        """Send a message and get a response from the AI doctor."""
        self.conversation_history.append({"role": "user", "content": user_message})
        return self._get_response(user_message)

    def analyze_prescription(self, prescription_text: str) -> str:
        """Analyze a prescription using AI."""
        messages = [
            {"role": "system", "content": PRESCRIPTION_ANALYZER_PROMPT},
            {
                "role": "user",
                "content": f"Please analyze this prescription:\n\n{prescription_text}",
            },
        ]
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.3,
                max_tokens=2000,
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error analyzing prescription: {str(e)}"

    def get_diabetes_advice(self, patient_data: dict) -> str:
        """Get specialized diabetes management advice."""
        diabetes_prompt = self._build_diabetes_prompt(patient_data)
        messages = [
            {"role": "system", "content": DOCTOR_SYSTEM_PROMPT},
            {"role": "user", "content": diabetes_prompt},
        ]
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.4,
                max_tokens=2500,
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error getting diabetes advice: {str(e)}"

    def get_nutrition_plan(self, patient_data: dict) -> str:
        """Generate a personalized nutrition plan."""
        nutrition_prompt = self._build_nutrition_prompt(patient_data)
        messages = [
            {"role": "system", "content": DOCTOR_SYSTEM_PROMPT},
            {"role": "user", "content": nutrition_prompt},
        ]
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.4,
                max_tokens=3000,
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error generating nutrition plan: {str(e)}"

    def _get_response(self, user_message: str) -> str:
        """Get a response from OpenAI."""
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=self.conversation_history,
                temperature=0.6,
                max_tokens=1500,
            )
            assistant_message = response.choices[0].message.content
            self.conversation_history.append(
                {"role": "assistant", "content": assistant_message}
            )
            return assistant_message
        except Exception as e:
            return f"I apologize, I'm experiencing a technical issue: {str(e)}"

    def _build_patient_context(self, info: dict) -> str:
        """Build patient context string from profile data."""
        lines = []
        field_labels = {
            "name": "Name",
            "age": "Age",
            "gender": "Gender",
            "weight": "Weight (kg)",
            "height": "Height (cm)",
            "blood_group": "Blood Group",
            "diabetes_type": "Diabetes Type",
            "hba1c": "HbA1c (%)",
            "fasting_glucose": "Fasting Glucose (mg/dL)",
            "pp_glucose": "PP Glucose (mg/dL)",
            "medications": "Current Medications",
            "allergies": "Known Allergies",
            "family_history": "Family History",
            "diet_type": "Diet Type",
            "exercise": "Exercise Routine",
            "city": "City",
        }
        for key, label in field_labels.items():
            if key in info and info[key]:
                lines.append(f"- {label}: {info[key]}")
        return "\n".join(lines)

    def _build_diabetes_prompt(self, data: dict) -> str:
        """Build a comprehensive diabetes consultation prompt."""
        prompt = "Please provide comprehensive diabetes management advice for this patient:\n\n"
        if data.get("diabetes_type"):
            prompt += f"Diabetes Type: {data['diabetes_type']}\n"
        if data.get("hba1c"):
            prompt += f"HbA1c: {data['hba1c']}%\n"
        if data.get("fasting_glucose"):
            prompt += f"Fasting Glucose: {data['fasting_glucose']} mg/dL\n"
        if data.get("pp_glucose"):
            prompt += f"Post-Prandial Glucose: {data['pp_glucose']} mg/dL\n"
        if data.get("medications"):
            prompt += f"Current Medications: {data['medications']}\n"
        if data.get("complications"):
            prompt += f"Complications: {data['complications']}\n"
        if data.get("duration"):
            prompt += f"Duration of Diabetes: {data['duration']}\n"
        prompt += (
            "\nPlease include:\n"
            "1. Assessment of current glucose control\n"
            "2. Medication suggestions (Indian brands and generics)\n"
            "3. Lifestyle modifications specific to Indian lifestyle\n"
            "4. Monitoring schedule\n"
            "5. Warning signs to watch for\n"
            "6. When to seek immediate medical help\n"
        )
        return prompt

    def _build_nutrition_prompt(self, data: dict) -> str:
        """Build a nutrition plan prompt."""
        prompt = "Please create a detailed Indian nutrition plan for this patient:\n\n"
        if data.get("diet_type"):
            prompt += f"Diet Preference: {data['diet_type']}\n"
        if data.get("diabetes_type"):
            prompt += f"Diabetes Type: {data['diabetes_type']}\n"
        if data.get("weight"):
            prompt += f"Weight: {data['weight']} kg\n"
        if data.get("height"):
            prompt += f"Height: {data['height']} cm\n"
        if data.get("age"):
            prompt += f"Age: {data['age']}\n"
        if data.get("activity_level"):
            prompt += f"Activity Level: {data['activity_level']}\n"
        if data.get("region"):
            prompt += f"Region: {data['region']} (consider local cuisine)\n"
        if data.get("allergies"):
            prompt += f"Food Allergies/Restrictions: {data['allergies']}\n"
        prompt += (
            "\nPlease provide:\n"
            "1. Daily calorie target\n"
            "2. Macronutrient breakdown\n"
            "3. Sample 7-day meal plan with Indian foods\n"
            "4. Foods to eat freely, in moderation, and to avoid\n"
            "5. Glycemic index guide for common Indian foods\n"
            "6. Healthy Indian snack options\n"
            "7. Hydration and supplement recommendations\n"
            "8. Meal timing guidance for blood sugar management\n"
        )
        return prompt

    def get_summary(self) -> str:
        """Get a summary of the current consultation."""
        if len(self.conversation_history) <= 2:
            return "No consultation data to summarize."
        summary_request = (
            "Please provide a brief medical summary of this consultation including:\n"
            "1. Chief complaints discussed\n"
            "2. Key findings\n"
            "3. Recommendations given\n"
            "4. Medications suggested\n"
            "5. Follow-up plan\n"
            "Format it as a professional medical summary."
        )
        self.conversation_history.append({"role": "user", "content": summary_request})
        return self._get_response(summary_request)

    def reset(self):
        """Reset the conversation."""
        self.conversation_history = []
        self.patient_profile = {}
