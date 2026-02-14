# 🎙️ LiveKit Voice Agent Tutorial

A comprehensive voice assistant built with LiveKit, OpenAI, and Python. This project demonstrates how to create an AI-powered voice agent that can interact naturally with users through speech.

## 🌟 Features

### Part 1: Basic Voice Assistant
- ✅ Voice Activity Detection (VAD) using Silero
- ✅ Speech-to-Text using OpenAI Whisper
- ✅ Natural language processing with GPT-4
- ✅ Text-to-Speech with OpenAI TTS
- ✅ Custom functions (weather, jokes)
- ✅ Real-time voice interaction

### Part 2: Advanced Voice Assistant
- ✅ All features from Part 1
- ✅ Enhanced weather with temperature units
- ✅ Current time and date
- ✅ Reminder system
- ✅ Calculator functionality
- ✅ Categorized jokes
- ✅ Better error handling
- ✅ Improved logging

## 📋 Prerequisites

- Python 3.8 or higher
- LiveKit account ([sign up here](https://livekit.io))
- OpenAI API key ([get one here](https://platform.openai.com/api-keys))

## 🚀 Quick Start (Windows)

### Option 1: Automated Setup (Recommended)

```powershell
# 1. Run the setup script
.\setup.ps1

# 2. Edit .env file with your API keys
notepad .env

# 3. Activate virtual environment
.\venv\Scripts\Activate.ps1

# 4. Run the agent
python livekit_agent_tutorial_part1.py dev
```

### Option 2: Manual Setup

```powershell
# 1. Create virtual environment
python -m venv venv

# 2. Activate virtual environment
.\venv\Scripts\Activate.ps1

# 3. Install dependencies
pip install -r requirements.txt

# 4. Setup environment variables
copy env.example .env
notepad .env  # Add your API keys

# 5. Run the agent
python livekit_agent_tutorial_part1.py dev
```

## 🐧 Quick Start (Linux/Mac)

### Option 1: Automated Setup (Recommended)

```bash
# 1. Make setup script executable
chmod +x setup.sh

# 2. Run the setup script
./setup.sh

# 3. Edit .env file with your API keys
nano .env

# 4. Activate virtual environment
source venv/bin/activate

# 5. Run the agent
python livekit_agent_tutorial_part1.py dev
```

### Option 2: Manual Setup

```bash
# 1. Create virtual environment
python3 -m venv venv

# 2. Activate virtual environment
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Setup environment variables
cp env.example .env
nano .env  # Add your API keys

# 5. Run the agent
python livekit_agent_tutorial_part1.py dev
```

## ⚙️ Configuration

Edit the `.env` file with your credentials:

```env
# Required: LiveKit Configuration
LIVEKIT_URL=wss://your-project.livekit.cloud
LIVEKIT_API_KEY=your-api-key
LIVEKIT_API_SECRET=your-api-secret

# Required: OpenAI Configuration
OPENAI_API_KEY=sk-your-openai-key

# Optional: Fal.ai (for advanced features)
FAL_KEY=your-fal-key

# Optional: Agent Configuration
AGENT_NAME=VoiceAssistant
LOG_LEVEL=INFO
```

### Getting Your LiveKit Credentials

1. Go to [LiveKit Cloud](https://cloud.livekit.io)
2. Create a new project or select existing one
3. Go to Settings → Keys
4. Copy your:
   - WebSocket URL (LIVEKIT_URL)
   - API Key (LIVEKIT_API_KEY)
   - API Secret (LIVEKIT_API_SECRET)

### Getting Your OpenAI API Key

1. Go to [OpenAI Platform](https://platform.openai.com/api-keys)
2. Create a new API key
3. Copy the key (starts with `sk-`)

## 🎯 Usage

### Development Mode

Run the agent locally for testing:

```bash
# Basic version
python livekit_agent_tutorial_part1.py dev

# Advanced version
python livekit_agent_tutorial_part2.py dev
```

This will:
- Start a local development server
- Create a test room
- Provide a URL to test the agent in your browser

### Production Mode

Deploy the agent to handle real traffic:

```bash
python livekit_agent_tutorial_part1.py start
```

## 🗣️ Interacting with the Agent

Once running, you can:

### Part 1 Commands:
- "What's the weather in San Francisco?"
- "Tell me a joke"
- General conversation

### Part 2 Commands:
- "What's the weather in London in celsius?"
- "What time is it?"
- "Set a reminder to call mom in 5 minutes"
- "Calculate 25 times 4"
- "Tell me a programming joke"
- "Tell me a science joke"

## 📁 Project Structure

```
livekit-voice-agent/
├── livekit_agent_tutorial_part1.py  # Basic voice agent
├── livekit_agent_tutorial_part2.py  # Advanced voice agent
├── requirements.txt                  # Python dependencies
├── env.example                       # Environment template
├── .env                             # Your credentials (create this)
├── setup.sh                         # Linux/Mac setup script
├── setup.ps1                        # Windows setup script
└── README.md                        # This file
```

## 🔧 Troubleshooting

### "Module not found" errors
```bash
# Make sure virtual environment is activated
source venv/bin/activate  # Linux/Mac
.\venv\Scripts\Activate.ps1  # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

### Connection errors
- Verify your LiveKit credentials in `.env`
- Check that LIVEKIT_URL starts with `wss://`
- Ensure your LiveKit project is active

### OpenAI errors
- Verify your OpenAI API key is correct
- Check you have sufficient credits
- Ensure the key has proper permissions

### Audio issues
- Check your microphone permissions
- Test in a different browser
- Verify your internet connection

## 📚 Learn More

- [LiveKit Documentation](https://docs.livekit.io)
- [LiveKit Agents Guide](https://docs.livekit.io/agents)
- [OpenAI API Reference](https://platform.openai.com/docs)

## 🤝 Contributing

Feel free to submit issues and enhancement requests!

## 📄 License

This project is open source and available under the MIT License.

## 🎉 Next Steps

1. **Customize the System Prompt**: Edit the agent's personality in the code
2. **Add More Functions**: Create custom functions for your use case
3. **Deploy to Production**: Use LiveKit Cloud for production deployment
4. **Add Persistence**: Store conversation history in a database
5. **Multi-language Support**: Add support for multiple languages

---

**Happy Building! 🚀**

If you have questions, check the [LiveKit Discord](https://livekit.io/discord) community.
