# LiveKit Voice Agent Setup Script for Windows
# This script automates the setup process for the LiveKit voice agent

Write-Host "🚀 LiveKit Voice Agent Setup" -ForegroundColor Cyan
Write-Host "==============================" -ForegroundColor Cyan
Write-Host ""

# Check Python version
Write-Host "📋 Checking Python version..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ Found $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Python not found. Please install Python 3.8 or higher." -ForegroundColor Red
    exit 1
}
Write-Host ""

# Create virtual environment
Write-Host "🔧 Creating virtual environment..." -ForegroundColor Yellow
if (Test-Path "venv") {
    Write-Host "⚠️  Virtual environment already exists. Skipping creation." -ForegroundColor Yellow
} else {
    python -m venv venv
    Write-Host "✓ Virtual environment created" -ForegroundColor Green
}
Write-Host ""

# Activate virtual environment
Write-Host "🔌 Activating virtual environment..." -ForegroundColor Yellow
& ".\venv\Scripts\Activate.ps1"
Write-Host "✓ Virtual environment activated" -ForegroundColor Green
Write-Host ""

# Upgrade pip
Write-Host "📦 Upgrading pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip --quiet
Write-Host "✓ pip upgraded" -ForegroundColor Green
Write-Host ""

# Install dependencies
Write-Host "📚 Installing dependencies..." -ForegroundColor Yellow
pip install -r requirements.txt --quiet
Write-Host "✓ Dependencies installed" -ForegroundColor Green
Write-Host ""

# Setup environment file
Write-Host "⚙️  Setting up environment variables..." -ForegroundColor Yellow
if (Test-Path ".env") {
    Write-Host "⚠️  .env file already exists. Skipping creation." -ForegroundColor Yellow
} else {
    Copy-Item "env.example" ".env"
    Write-Host "✓ Created .env file from env.example" -ForegroundColor Green
    Write-Host "⚠️  IMPORTANT: Please edit .env and add your API keys!" -ForegroundColor Yellow
}
Write-Host ""

# Display next steps
Write-Host "✅ Setup complete!" -ForegroundColor Green
Write-Host ""
Write-Host "📝 Next steps:" -ForegroundColor Cyan
Write-Host "1. Edit .env file and add your API keys:"
Write-Host "   - LIVEKIT_URL, LIVEKIT_API_KEY, LIVEKIT_API_SECRET"
Write-Host "   - OPENAI_API_KEY"
Write-Host ""
Write-Host "2. Activate the virtual environment (if not already active):"
Write-Host "   .\venv\Scripts\Activate.ps1"
Write-Host ""
Write-Host "3. Run the agent in development mode:"
Write-Host "   python livekit_agent_tutorial_part1.py dev"
Write-Host ""
Write-Host "   Or run the advanced version:"
Write-Host "   python livekit_agent_tutorial_part2.py dev"
Write-Host ""
Write-Host "4. For production deployment:"
Write-Host "   python livekit_agent_tutorial_part1.py start"
Write-Host ""
Write-Host "Happy coding! 🎉" -ForegroundColor Cyan
