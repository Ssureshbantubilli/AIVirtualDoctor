# SETUP GUIDE - Virtual Doctor Frontend

## 🎯 Quick Setup (5 minutes)

### Prerequisites
- **Python 3.8+** - Backend
- **Node.js 16+** - Frontend
- **OpenAI API Key** - From https://platform.openai.com/api-keys

---

## 📋 Option 1: Automated Setup

### macOS/Linux
```bash
chmod +x setup.sh
./setup.sh
```

### Windows
```bash
setup.bat
```

---

## 📋 Option 2: Manual Setup

### Step 1: Backend Setup

```bash
# Create virtual environment
python3 -m venv .venv

# Activate virtual environment
# On macOS/Linux:
source .venv/bin/activate
# On Windows:
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
echo "OPENAI_API_KEY=your_api_key_here" > .env
```

### Step 2: Start Backend

```bash
python api.py
```

Expected output:
```
 * Serving Flask app
 * Running on http://0.0.0.0:5000
```

### Step 3: Frontend Setup (New Terminal)

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Expected output:
```
  VITE v4.4.0  ready in 245 ms

  ➜  Local:   http://localhost:3000/
  ➜  press h to show help
```

### Step 4: Open in Browser

Open: **http://localhost:3000**

---

## 🖥️ Features You Can Try

### 1. **Home Page**
- Overview of all features
- Quick access buttons
- Stats and information

### 2. **AI Doctor Consultation**
- Enter patient information (optional)
- Chat with Dr. VirtualDoc
- Get medical guidance
- Export summary

### 3. **Diabetes Care**
- Enter health metrics
- Get personalized assessment
- View recommendations

### 4. **Nutrition Advisory**
- Personalized diet plans
- Indian food recommendations
- Calorie tracking

### 5. **Prescription Analysis**
- Analyze your medicines
- Understand dosages
- Drug interactions

### 6. **Find Doctors**
- Search by city
- Filter by specialty
- View doctor profiles

---

## 🚀 Development

### Frontend Development

```bash
cd frontend

# Start dev server with hot reload
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

### Backend Development

```bash
# Flask runs in debug mode
python api.py

# The API will reload on file changes
```

---

## 📁 Project Structure

```
frontend/
├── src/
│   ├── pages/
│   │   ├── HomePage.jsx
│   │   ├── ConsultationPage.jsx
│   │   ├── DiabetesPage.jsx
│   │   ├── NutritionPage.jsx
│   │   ├── PrescriptionPage.jsx
│   │   └── DoctorsPage.jsx
│   ├── components/
│   │   └── Navbar.jsx
│   ├── services/
│   │   └── api.js
│   ├── App.jsx
│   ├── main.jsx
│   └── index.css
├── index.html
├── vite.config.js
├── tailwind.config.js
└── package.json
```

---

## 🔧 Troubleshooting

### Port 3000 Already in Use (Frontend)

```bash
# Find process using port 3000
lsof -i :3000  # macOS/Linux
netstat -ano | findstr :3000  # Windows

# Kill the process or use different port
PORT=3001 npm run dev
```

### Port 5000 Already in Use (Backend)

```bash
# Find process using port 5000
lsof -i :5000  # macOS/Linux
netstat -ano | findstr :5000  # Windows

# Kill the process or modify api.py:
# Change: app.run(port=5000)
# To:     app.run(port=5001)
```

### Module Not Found Errors

```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
npm install --force
```

### API Connection Errors

Ensure:
1. Backend running: `python api.py` (should see Flask running message)
2. Frontend VITE_API_URL set correctly in `.env`
3. CORS enabled in backend ✅ (already configured)

### OpenAI API Key Issues

```bash
# Check if .env exists
cat .env

# Verify API key
curl -H "Authorization: Bearer YOUR_KEY" \
  https://api.openai.com/v1/models
```

---

## 📦 Build for Production

```bash
# Build frontend
cd frontend
npm run build

# This creates optimized files in dist/
# Deploy dist/ folder to your hosting
```

---

## 📝 Environment Variables

### Backend (.env)
```
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4o
```

### Frontend (.env)
```
VITE_API_URL=http://localhost:5000/api
```

---

## 🎨 Customization

### Theme Colors
Edit `frontend/tailwind.config.js`:
```js
colors: {
  primary: {
    50: '#f0f9ff',
    500: '#0ea5e9',  // Change this
  }
}
```

### API Endpoints
Edit `frontend/src/services/api.js` to change API base URL.

---

## ✅ Testing Checklist

- [ ] Backend starts without errors
- [ ] Frontend loads at http://localhost:3000
- [ ] Navbar displays all menu items
- [ ] Each page navigates correctly
- [ ] Chat sends a test message
- [ ] Forms validate input
- [ ] Browser console has no errors

---

## 🆘 Need Help?

1. Check if both services are running
2. Look at browser console (F12) for errors
3. Check terminal output for backend errors
4. Verify API key is correct
5. Ensure ports 3000 and 5000 are free

---

**Happy Coding! 🏥✨**
