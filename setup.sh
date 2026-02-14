#!/bin/bash

# LiveKit Voice Agent Setup Script
# This script automates the setup process for the LiveKit voice agent

set -e  # Exit on error

echo "🚀 LiveKit Voice Agent Setup"
echo "=============================="
echo ""

# Check Python version
echo "📋 Checking Python version..."
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Found Python $python_version"
echo ""

# Create virtual environment
echo "🔧 Creating virtual environment..."
if [ -d "venv" ]; then
    echo "⚠️  Virtual environment already exists. Skipping creation."
else
    python3 -m venv venv
    echo "✓ Virtual environment created"
fi
echo ""

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source venv/bin/activate
echo "✓ Virtual environment activated"
echo ""

# Upgrade pip
echo "📦 Upgrading pip..."
pip install --upgrade pip --quiet
echo "✓ pip upgraded"
echo ""

# Install dependencies
echo "📚 Installing dependencies..."
pip install -r requirements.txt --quiet
echo "✓ Dependencies installed"
echo ""

# Setup environment file
echo "⚙️  Setting up environment variables..."
if [ -f ".env" ]; then
    echo "⚠️  .env file already exists. Skipping creation."
else
    cp env.example .env
    echo "✓ Created .env file from env.example"
    echo "⚠️  IMPORTANT: Please edit .env and add your API keys!"
fi
echo ""

# Display next steps
echo "✅ Setup complete!"
echo ""
echo "📝 Next steps:"
echo "1. Edit .env file and add your API keys:"
echo "   - LIVEKIT_URL, LIVEKIT_API_KEY, LIVEKIT_API_SECRET"
echo "   - OPENAI_API_KEY"
echo ""
echo "2. Activate the virtual environment (if not already active):"
echo "   source venv/bin/activate"
echo ""
echo "3. Run the agent in development mode:"
echo "   python livekit_agent_tutorial_part1.py dev"
echo ""
echo "   Or run the advanced version:"
echo "   python livekit_agent_tutorial_part2.py dev"
echo ""
echo "4. For production deployment:"
echo "   python livekit_agent_tutorial_part1.py start"
echo ""
echo "Happy coding! 🎉"
