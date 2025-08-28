#!/bin/bash

# Labellerr SDK Setup Script
# This script helps set up the fruit annotation project

echo "🍎 Labellerr SDK: Fruit Ripeness Classification Setup"
echo "=================================================="

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8+ first."
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip first."
    exit 1
fi

echo "✅ pip3 found: $(pip3 --version)"

# Create virtual environment
echo "📦 Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📚 Installing dependencies..."
pip install -r requirements.txt

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "🔑 Creating .env file from template..."
    cp env_template.txt .env
    echo "⚠️  Please edit .env file with your Labellerr API credentials"
    echo "   Required: LABELLERR_CLIENT_ID, LABELLERR_API_KEY, LABELLERR_API_SECRET, LABELLERR_EMAIL"
else
    echo "✅ .env file already exists"
fi

# Check Kaggle credentials
if [ ! -f ~/.kaggle/kaggle.json ]; then
    echo "⚠️  Kaggle API credentials not found"
    echo "   Please download kaggle.json from Kaggle and place it in ~/.kaggle/"
    echo "   Then run: chmod 600 ~/.kaggle/kaggle.json"
else
    echo "✅ Kaggle credentials found"
fi

echo ""
echo "🎉 Setup complete!"
echo ""
echo "Next steps:"
echo "1. Edit .env file with your Labellerr credentials"
echo "2. Ensure Kaggle API is configured"
echo "3. Run: python fruit_annotation.py"
echo ""
echo "📖 For detailed instructions, see README.md"
