@echo off
REM Labellerr SDK Setup Script for Windows
REM This script helps set up the fruit annotation project

echo 🍎 Labellerr SDK: Fruit Ripeness Classification Setup
echo ==================================================

REM Check if Python 3 is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH. Please install Python 3.8+ first.
    pause
    exit /b 1
)

echo ✅ Python found: 
python --version

REM Check if pip is installed
pip --version >nul 2>&1
if errorlevel 1 (
    echo ❌ pip is not installed. Please install pip first.
    pause
    exit /b 1
)

echo ✅ pip found:
pip --version

REM Create virtual environment
echo 📦 Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo 📚 Installing dependencies...
pip install -r requirements.txt

REM Create .env file if it doesn't exist
if not exist .env (
    echo 🔑 Creating .env file from template...
    copy env_template.txt .env
    echo ⚠️  Please edit .env file with your Labellerr API credentials
    echo    Required: LABELLERR_CLIENT_ID, LABELLERR_API_KEY, LABELLERR_API_SECRET, LABELLERR_EMAIL
) else (
    echo ✅ .env file already exists
)

REM Check Kaggle credentials
if not exist "%USERPROFILE%\.kaggle\kaggle.json" (
    echo ⚠️  Kaggle API credentials not found
    echo    Please download kaggle.json from Kaggle and place it in %USERPROFILE%\.kaggle\
) else (
    echo ✅ Kaggle credentials found
)

echo.
echo 🎉 Setup complete!
echo.
echo Next steps:
echo 1. Edit .env file with your Labellerr credentials
echo 2. Ensure Kaggle API is configured
echo 3. Run: python fruit_annotation.py
echo.
echo 📖 For detailed instructions, see README.md
pause
