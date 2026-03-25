#!/usr/bin/env python3
"""
Virtual Doctor - Complete Setup & Launch Script (Python - Cross-Platform)

This script sets up and launches the Virtual Doctor application with both backend and frontend.
It works on Windows, macOS, and Linux.

Usage:
    python3 launcher.py
    # or
    ./launcher.py (on macOS/Linux)
"""

import os
import sys
import subprocess
import time
import shutil
import platform
from pathlib import Path

# Color codes for output
class Colors:
    BLUE = '\033[0;34m'
    GREEN = '\033[0;32m'
    YELLOW = '\033[1;33m'
    RED = '\033[0;31m'
    NC = '\033[0m'  # No Color

    @staticmethod
    def disable_on_windows():
        if platform.system() == 'Windows':
            Colors.BLUE = ''
            Colors.GREEN = ''
            Colors.YELLOW = ''
            Colors.RED = ''
            Colors.NC = ''

Colors.disable_on_windows()

def print_header(text):
    print(f"\n{Colors.BLUE}{'='*60}{Colors.NC}")
    print(f"{Colors.BLUE}{text}{Colors.NC}")
    print(f"{Colors.BLUE}{'='*60}{Colors.NC}\n")

def print_success(text):
    print(f"{Colors.GREEN}✓ {text}{Colors.NC}")

def print_warning(text):
    print(f"{Colors.YELLOW}⚠️  {text}{Colors.NC}")

def print_error(text):
    print(f"{Colors.RED}✗ {text}{Colors.NC}")

def print_info(text):
    print(f"{Colors.BLUE}ℹ {text}{Colors.NC}")

def check_command(cmd):
    """Check if a command exists on the system."""
    return shutil.which(cmd) is not None

def run_command(cmd, description="", shell=False):
    """Run a command and return success status."""
    try:
        if description:
            print(f"  {description}...", end=' ', flush=True)
        
        result = subprocess.run(
            cmd,
            shell=shell,
            capture_output=True,
            text=True,
            check=False
        )
        
        if result.returncode == 0:
            if description:
                print(f"{Colors.GREEN}Done{Colors.NC}")
            return True
        else:
            if description:
                print(f"{Colors.RED}Failed{Colors.NC}")
            if result.stderr:
                print(f"    Error: {result.stderr[:100]}")
            return False
    except Exception as e:
        if description:
            print(f"{Colors.RED}Error{Colors.NC}")
        print(f"    {str(e)[:100]}")
        return False

def main():
    print(f"\n{Colors.BLUE}╔════════════════════════════════════════════════════════════╗{Colors.NC}")
    print(f"{Colors.BLUE}║     Virtual Doctor - Complete Setup & Launch Script        ║{Colors.NC}")
    print(f"{Colors.BLUE}╚════════════════════════════════════════════════════════════╝{Colors.NC}\n")

    # Get the script directory
    script_dir = Path(__file__).parent.absolute()
    os.chdir(script_dir)
    print_info(f"Working directory: {script_dir}\n")

    # Check if .env file exists
    if not Path('.env').exists():
        print_warning(".env file not found!")
        if Path('.env.example').exists():
            print("Creating .env from .env.example...")
            shutil.copy('.env.example', '.env')
            print_success(".env file created")
            print_warning("Please update the OPENAI_API_KEY in .env before running the app")
        else:
            print_error("No .env.example file found")
            print("Please create a .env file with your configuration")
            return False
    else:
        print_success(".env file exists")

    print()

    # Setup Python Backend
    print_header("[1/4] Setting up Python Backend")

    # Check Python
    if not check_command('python3') and not check_command('python'):
        print_error("Python is not installed or not in PATH")
        print("Please install Python from https://www.python.org/")
        return False

    python_cmd = 'python3' if check_command('python3') else 'python'
    result = run_command([python_cmd, '--version'], "Checking Python version")
    if not result:
        print_error("Could not determine Python version")
        return False

    # Create virtual environment
    if not Path('.venv').exists():
        print("Creating Python virtual environment...")
        run_command([python_cmd, '-m', 'venv', '.venv'], "Creating virtual environment")
        print_success("Virtual environment created")
    else:
        print_success("Virtual environment already exists")

    # Determine venv activation command
    if platform.system() == 'Windows':
        venv_python = Path('.venv/Scripts/python.exe')
        pip_cmd = Path('.venv/Scripts/pip.exe')
    else:
        venv_python = Path('.venv/bin/python')
        pip_cmd = Path('.venv/bin/pip')

    # Install/upgrade pip
    run_command([str(venv_python), '-m', 'pip', 'install', '--upgrade', 'pip'], "Upgrading pip")
    print_success("Pip upgraded")

    # Install Python dependencies
    if Path('requirements.txt').exists():
        run_command([str(pip_cmd), 'install', '-r', 'requirements.txt'], "Installing Python dependencies")
        print_success("Python dependencies installed")
    else:
        print_warning("requirements.txt not found")

    print()

    # Setup Frontend
    print_header("[2/4] Setting up React Frontend")

    # Check Node.js
    if not check_command('node'):
        print_error("Node.js is not installed")
        print("Please install Node.js from https://nodejs.org/")
        return False

    # Get Node version
    result = subprocess.run(['node', '--version'], capture_output=True, text=True)
    node_version = result.stdout.strip() if result.returncode == 0 else "unknown"
    print_success(f"Node.js is installed ({node_version})")

    # Install frontend dependencies
    frontend_dir = Path('frontend')
    if not (frontend_dir / 'node_modules').exists():
        print("Installing frontend dependencies (this may take a minute)...")
        os.chdir(frontend_dir)
        run_command(['npm', 'install'], "Installing npm packages")
        os.chdir(script_dir)
        print_success("Frontend dependencies installed")
    else:
        print_success("Frontend dependencies already installed")

    print()

    # Verify setup
    print_header("[3/4] Verifying Setup")

    # Test Python imports
    test_imports = [str(venv_python), '-c', 'import flask; import openai; import requests']
    if run_command(test_imports):
        print_success("Python dependencies verified")
    else:
        print_warning("Some Python packages may be missing")

    # Verify key files
    backend_files = all(Path(f).exists() for f in ['main.py', 'api.py', 'config.py'])
    if backend_files:
        print_success("Backend files verified")
    else:
        print_warning("Some backend files may be missing")

    frontend_files = (frontend_dir / 'package.json').exists() and (frontend_dir / 'src').exists()
    if frontend_files:
        print_success("Frontend files verified")
    else:
        print_warning("Some frontend files may be missing")

    print()

    # Launch Applications
    print_header("[4/4] Launching Applications")

    print_info("Starting Frontend (React + Vite)...")
    # Launch frontend
    frontend_cmd = f"cd {frontend_dir} && npm run dev"
    if platform.system() == 'Windows':
        subprocess.Popen(f'cmd /c {frontend_cmd}', shell=True)
    else:
        subprocess.Popen(frontend_cmd, shell=True)
    print_success("Frontend started")

    time.sleep(2)

    print_info("Starting Backend (Flask API)...")
    # Launch backend
    backend_cmd = f"{str(venv_python)} api.py"
    if platform.system() == 'Windows':
        subprocess.Popen(f'cmd /c {backend_cmd}', shell=True)
    else:
        subprocess.Popen(backend_cmd, shell=True)
    print_success("Backend API started")

    # Final instructions
    print()
    print(f"{Colors.GREEN}╔════════════════════════════════════════════════════════════╗{Colors.NC}")
    print(f"{Colors.GREEN}║           ✓ Virtual Doctor is Ready!                       ║{Colors.NC}")
    print(f"{Colors.GREEN}╚════════════════════════════════════════════════════════════╝{Colors.NC}")
    print()
    print(f"{Colors.BLUE}📍 Access Points:{Colors.NC}")
    print(f"{Colors.BLUE}   • Frontend:  {Colors.YELLOW}http://localhost:5173{Colors.NC}")
    print(f"{Colors.BLUE}   • Backend:   {Colors.YELLOW}http://localhost:5000{Colors.NC}")
    print()
    print(f"{Colors.BLUE}🛑 To stop the application:{Colors.NC}")
    print(f"{Colors.BLUE}   • Press Ctrl+C in the command windows{Colors.NC}")
    print()
    print(f"{Colors.YELLOW}The applications are now running in separate windows.{Colors.NC}\n")

    return True

if __name__ == '__main__':
    try:
        success = main()
        if not success:
            sys.exit(1)
    except KeyboardInterrupt:
        print(f"\n{Colors.GREEN}✓ Launcher interrupted by user{Colors.NC}")
        sys.exit(0)
    except Exception as e:
        print_error(f"An unexpected error occurred: {str(e)}")
        sys.exit(1)
