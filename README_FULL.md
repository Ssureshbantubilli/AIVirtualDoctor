# Virtual Doctor - AI Health Assistant

A comprehensive AI-powered health assistant specialized for Indian patients. Features include interactive consultations with an AI doctor, diabetes care assessment, personalized nutrition advice, prescription analysis, and doctor recommendations.

## 📋 Project Structure

```
ClaudeVirtualDoctor/
├── api.py                 # Flask backend API
├── main.py               # CLI application (original)
├── config.py             # Configuration settings
├── requirements.txt      # Python dependencies
├── package.json          # Frontend dependencies (if running web version)
│
├── modules/              # Backend modules
│   ├── conversation_engine.py
│   ├── diabetes_care.py
│   ├── nutrition_advisor.py
│   ├── prescription_analyzer.py
│   └── doctor_recommender.py
│
├── utils/                # Utility functions
│   ├── helpers.py
│   └── __init__.py
│
├── data/                 # Data files
│
└── frontend/             # React frontend
    ├── src/
    │   ├── pages/
    │   ├── components/
    │   ├── services/
    │   ├── App.jsx
    │   └── main.jsx
    ├── index.html
    ├── package.json
    └── vite.config.js
```

## 🚀 Quick Start

### Option 1: CLI Mode (Original)
```bash
python main.py
```

### Option 2: Web Frontend + Backend API

#### Prerequisites
- Python 3.8+
- Node.js 16+
- OpenAI API Key

#### Step 1: Setup Backend
```bash
# Install Python dependencies
pip install -r requirements.txt

# Create .env file
echo "OPENAI_API_KEY=your_key_here" > .env

# Start Flask server
python api.py
```

The API will run on: `http://localhost:5000`

#### Step 2: Setup Frontend
```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

The frontend will run on: `http://localhost:3000`

## 🎯 Features

### 1. AI Doctor Consultation
- Real-time interactive chat with Dr. VirtualDoc
- Personalized responses based on patient profile
- Medical history tracking
- Consultation summary generation

### 2. Diabetes Care
- Complete diabetes profile assessment
- Blood sugar metrics tracking
- HbA1c analysis
- Medication management
- Risk assessment

### 3. Nutrition Advisory
- Personalized Indian diet recommendations
- Caloric tracking
- Health condition-specific plans
- Dietary preference support

### 4. Prescription Analyzer
- AI-powered prescription analysis
- Drug interaction checking
- Dosage verification
- Medicine information

### 5. Doctor Finder
- Search specialists by location
- Filter by specialty (Endocrinology, Cardiology, etc.)
- Doctor profiles and ratings
- Contact information

## 🛠️ Configuration

### Environment Variables (.env)
```
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-4o
```

### Supported Cities (India)
- Mumbai, Delhi, Bangalore, Hyderabad, Chennai, Kolkata, and more

## ⚠️ Medical Disclaimer

This AI Virtual Doctor is for **INFORMATIONAL PURPOSES ONLY**. It does NOT replace professional medical advice, diagnosis, or treatment. Always consult a qualified healthcare provider for medical decisions.

**In emergencies:** Call 108 (India) or visit your nearest hospital immediately.

## 📱 Supported Features

- ✅ Interactive AI Consultation
- ✅ Diabetes Care Assessment
- ✅ Nutrition Advisory
- ✅ Prescription Analysis
- ✅ Doctor Recommendations
- ✅ Multi-language support (English, Hindi)
- ✅ Culturally sensitive guidance for Indian patients

## 🔐 Security Notes

- Keep your OpenAI API key secure
- Never commit `.env` file to version control
- Use environment variables for sensitive data
- API key should have appropriate rate limits

## 📧 Support

For issues or feature requests, please contact the development team.

## 📄 License

This project is licensed under the MIT License.

---

**Version:** 1.0.0  
**Last Updated:** February 2026
