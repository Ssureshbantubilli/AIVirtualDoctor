# Virtual Doctor - Quick Launch Guide

This folder contains multiple convenient ways to setup and launch the Virtual Doctor application. Choose the method that works best for your operating system.

## ⚡ Quick Start

### 🍎 macOS / Linux
```bash
./launch.sh
```

### 🪟 Windows (PowerShell or Command Prompt)
```batch
launch.bat
```

### 🐍 Cross-Platform (Python)
```bash
python3 launcher.py
# or
./launcher.py
```

---

## 📋 What These Scripts Do

Each launcher script performs the following steps:

1. **Environment Check** - Verifies that Python, Node.js, and required files are present
2. **Python Setup** - Creates a virtual environment and installs Python dependencies
3. **Frontend Setup** - Installs React/Vite dependencies
4. **Verification** - Tests that all components are properly configured
5. **Launch Both Apps** - Starts the backend API and frontend server

---

## 🚀 After Launch

Once the scripts complete, the Virtual Doctor application will be running on:

- **Frontend (React)**: http://localhost:5173
- **Backend (Flask API)**: http://localhost:5000

Open your web browser and navigate to **http://localhost:5173** to access the application.

---

## 📝 Pre-Launch Requirements

### 1. **OpenAI API Key**
You need a valid OpenAI API key for the AI consultation features to work.

- If you don't have `.env`, the script automatically creates one from `.env.example`
- Edit `.env` and add your OpenAI API key:
  ```
  OPENAI_API_KEY=sk-your-actual-key-here
  ```

### 2. **System Requirements**
Before running any launcher, ensure you have:
- **Python 3.7+** - Download from https://www.python.org/
- **Node.js 14+** - Download from https://nodejs.org/
- **Git** (optional, for cloning updates)

---

## 🔧 Detailed Method Comparison

### 1. **Bash Script (launch.sh)** - Recommended for macOS/Linux
✅ **Pros:**
- Comprehensive error handling
- Clear colored output
- Automatic dependency detection
- Graceful shutdown handling
- Best performance

❌ **Cons:**
- Only works on Unix-like systems (macOS, Linux)

🔧 **Usage:**
```bash
./launch.sh
```

---

### 2. **Batch Script (launch.bat)** - Recommended for Windows
✅ **Pros:**
- Native Windows batch format
- Launches services in separate windows
- Easy to monitor running processes

❌ **Cons:**
- Only works on Windows
- Less detailed error messages than bash version

🔧 **Usage:**
```batch
launch.bat
```
Or double-click the file in Windows Explorer.

---

### 3. **Python Script (launcher.py)** - Best for Cross-Platform
✅ **Pros:**
- Works on Windows, macOS, and Linux
- Written in portable Python
- Detailed error reporting
- Easiest to customize

❌ **Cons:**
- Requires Python to be already installed
- Slightly slower startup than native scripts

🔧 **Usage:**
```bash
python3 launcher.py
# or simply
./launcher.py
```

---

## 🛑 Stopping the Application

### **macOS/Linux:**
Press `Ctrl+C` in the terminal where you ran the launcher.

### **Windows:**
- Close the command windows that opened, or
- Press `Ctrl+C` in each window

---

## 📊 Monitoring Running Services

### **Check Frontend Logs:**
```bash
tail -f /tmp/frontend.log  # macOS/Linux
```

### **Check Backend Logs:**
```bash
tail -f /tmp/backend.log   # macOS/Linux
```

### **Find Running Processes:**
```bash
# macOS/Linux
ps aux | grep node      # Find frontend
ps aux | grep python    # Find backend

# Windows
tasklist | find "node"     # Find frontend
tasklist | find "python"   # Find backend
```

---

## 🐛 Troubleshooting

### **"Python not found"**
- Install Python from https://www.python.org/
- Ensure Python is added to your system PATH
- Verify: `python3 --version`

### **"Node not found"**
- Install Node.js from https://nodejs.org/
- Ensure Node is added to your system PATH
- Verify: `node --version`

### **"Port 5173 or 5000 already in use"**
Another application is using these ports:
```bash
# macOS/Linux - Find process using port 5173
lsof -i :5173
# Kill process
kill -9 <PID>

# Windows - Find process using port 5173
netstat -ano | findstr :5173
# Kill process (replace PID)
taskkill /PID <PID> /F
```

### **"OpenAI API key error"**
- Ensure `.env` file exists in the project root
- Verify `OPENAI_API_KEY` is set and valid
- Don't use quotes around the key

### **Frontend won't load after backend starts**
- Wait 30 seconds for Vite to compile
- Clear browser cache (Ctrl+Shift+Delete)
- Check http://localhost:5173 in browser console for errors

---

## 📦 Manual Setup (if scripts don't work)

If the scripts fail, you can manually set up:

```bash
# Setup Python
python3 -m venv .venv
source .venv/bin/activate  # macOS/Linux
.venv\Scripts\activate      # Windows
pip install -r requirements.txt

# Setup Frontend
cd frontend
npm install
npm run dev    # In terminal 1

# In another terminal, run backend
python3 api.py  # Terminal 2
```

---

## 📞 Support

For issues or questions, check:
- `SETUP_GUIDE.md` - Detailed setup instructions
- `README_FULL.md` - Complete feature documentation
- `DOCUMENTATION_INDEX.md` - All documentation files

---

**Enjoy using Virtual Doctor! 🏥✨**
