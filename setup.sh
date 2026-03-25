#!/bin/bash
# Virtual Doctor - Setup & Run Script

echo "🏥 Virtual Doctor - Setup Script"
echo "=================================="
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi
echo "✅ Python 3 found"

# Check Node (for frontend)
if ! command -v node &> /dev/null; then
    echo "⚠️  Node.js not found. Frontend setup will be skipped."
    echo "    Install Node.js from: https://nodejs.org/"
fi

# Setup Python environment
echo ""
echo "Setting up Python virtual environment..."
python3 -m venv .venv
source .venv/bin/activate

# Install Python dependencies
echo "Installing Python dependencies..."
pip install -r requirements.txt

# Check for API key
echo ""
echo "Checking for OpenAI API key..."
if [ ! -f .env ]; then
    echo "⚠️  .env file not found"
    echo "Please create .env file with:"
    echo "    OPENAI_API_KEY=your_key_here"
    echo ""
    read -p "Enter your OpenAI API key: " api_key
    echo "OPENAI_API_KEY=$api_key" > .env
    echo "✅ .env file created"
else
    echo "✅ .env file found"
fi

# Frontend setup
echo ""
read -p "Setup frontend? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    cd frontend
    echo "Installing frontend dependencies..."
    npm install
    echo "✅ Frontend dependencies installed"
    cd ..
fi

echo ""
echo "✅ Setup complete!"
echo ""
echo "To run the application:"
echo ""
echo "Backend (Terminal 1):"
echo "  source .venv/bin/activate"
echo "  python api.py"
echo ""
echo "Frontend (Terminal 2):"
echo "  cd frontend"
echo "  npm run dev"
echo ""
echo "Or run CLI version:"
echo "  source .venv/bin/activate"
echo "  python main.py"
echo ""
