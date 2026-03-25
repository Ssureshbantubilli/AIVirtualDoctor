#!/bin/bash

# Virtual Doctor - Complete Setup & Launch Script
# This script sets up and launches the Virtual Doctor application with both backend and frontend

set -e  # Exit on error

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Header
echo -e "${BLUE}╔════════════════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║     Virtual Doctor - Complete Setup & Launch Script        ║${NC}"
echo -e "${BLUE}╚════════════════════════════════════════════════════════════╝${NC}"
echo ""

# Get the script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# Check if .env file exists
if [ ! -f .env ]; then
    echo -e "${YELLOW}⚠️  .env file not found!${NC}"
    if [ -f .env.example ]; then
        echo -e "${YELLOW}Creating .env from .env.example...${NC}"
        cp .env.example .env
        echo -e "${GREEN}✓ .env file created${NC}"
        echo -e "${YELLOW}⚠️  Please update the OPENAI_API_KEY in .env before running the app${NC}"
    else
        echo -e "${RED}✗ No .env.example file found${NC}"
        echo -e "${YELLOW}Please create a .env file with your configuration${NC}"
        exit 1
    fi
fi

# Check for OPENAI_API_KEY
if ! grep -q "OPENAI_API_KEY=" .env || grep "OPENAI_API_KEY=" .env | grep -q "sk-"; then
    echo -e "${YELLOW}⚠️  WARNING: OPENAI_API_KEY may not be properly configured in .env${NC}"
    echo -e "${YELLOW}The app will still start, but AI features won't work without a valid key${NC}"
    echo ""
fi

# Setup Python Backend
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${BLUE}[1/4] Setting up Python Backend${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"

# Create virtual environment if it doesn't exist
if [ ! -d ".venv" ]; then
    echo "Creating Python virtual environment..."
    python3 -m venv .venv
    echo -e "${GREEN}✓ Virtual environment created${NC}"
else
    echo -e "${GREEN}✓ Virtual environment already exists${NC}"
fi

# Activate virtual environment
source .venv/bin/activate
echo -e "${GREEN}✓ Virtual environment activated${NC}"

# Install/upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip > /dev/null 2>&1
echo -e "${GREEN}✓ Pip upgraded${NC}"

# Install Python dependencies
echo "Installing Python dependencies..."
pip install -r requirements.txt > /dev/null 2>&1
echo -e "${GREEN}✓ Python dependencies installed${NC}"

# Setup Frontend
echo ""
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${BLUE}[2/4] Setting up React Frontend${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo -e "${RED}✗ Node.js is not installed${NC}"
    echo "Please install Node.js from https://nodejs.org/"
    exit 1
fi

echo -e "${GREEN}✓ Node.js is installed ($(node -v))${NC}"

# Install frontend dependencies
cd frontend
if [ ! -d "node_modules" ]; then
    echo "Installing frontend dependencies (this may take a minute)..."
    npm install > /dev/null 2>&1
    echo -e "${GREEN}✓ Frontend dependencies installed${NC}"
else
    echo -e "${GREEN}✓ Frontend dependencies already installed${NC}"
fi
cd ..

# Verify setup
echo ""
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${BLUE}[3/4] Verifying Setup${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"

# Test Python imports
python3 -c "import flask; import openai; import requests" 2>/dev/null && echo -e "${GREEN}✓ Python dependencies verified${NC}" || echo -e "${YELLOW}⚠️  Some Python packages may be missing${NC}"

# Verify key files
if [ -f "main.py" ] && [ -f "api.py" ] && [ -f "config.py" ]; then
    echo -e "${GREEN}✓ Backend files verified${NC}"
else
    echo -e "${RED}✗ Some backend files are missing${NC}"
fi

if [ -f "frontend/package.json" ] && [ -d "frontend/src" ]; then
    echo -e "${GREEN}✓ Frontend files verified${NC}"
else
    echo -e "${RED}✗ Some frontend files are missing${NC}"
fi

# Launch Applications
echo ""
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${BLUE}[4/4] Launching Applications${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"

# Launch frontend in background
echo "Starting Frontend (React + Vite)..."
cd frontend
npm run dev > /tmp/frontend.log 2>&1 &
FRONTEND_PID=$!
echo -e "${GREEN}✓ Frontend started (PID: $FRONTEND_PID)${NC}"
cd ..

# Wait a moment for frontend to start
sleep 2

# Launch backend API server
echo "Starting Backend (Flask API)..."
source .venv/bin/activate
python3 api.py > /tmp/backend.log 2>&1 &
BACKEND_PID=$!
echo -e "${GREEN}✓ Backend API started (PID: $BACKEND_PID)${NC}"

# Final instructions
echo ""
echo -e "${GREEN}╔════════════════════════════════════════════════════════════╗${NC}"
echo -e "${GREEN}║           ✓ Virtual Doctor is Ready!                       ║${NC}"
echo -e "${GREEN}╚════════════════════════════════════════════════════════════╝${NC}"
echo ""
echo -e "${BLUE}📍 Access Points:${NC}"
echo -e "${BLUE}   • Frontend:  ${YELLOW}http://localhost:5173${NC}"
echo -e "${BLUE}   • Backend:   ${YELLOW}http://localhost:5000${NC}"
echo ""
echo -e "${BLUE}📝 Logs:${NC}"
echo -e "${BLUE}   • Frontend logs: ${YELLOW}tail -f /tmp/frontend.log${NC}"
echo -e "${BLUE}   • Backend logs:  ${YELLOW}tail -f /tmp/backend.log${NC}"
echo ""
echo -e "${BLUE}🛑 To stop the application:${NC}"
echo -e "${BLUE}   • Press Ctrl+C${NC}"
echo ""
echo -e "${YELLOW}Note: Keep this terminal open. The applications will run in the background.${NC}"
echo ""

# Wait for user interrupt
trap "kill $FRONTEND_PID $BACKEND_PID 2>/dev/null; echo -e '${GREEN}✓ Applications stopped${NC}'; exit 0" SIGINT

wait
