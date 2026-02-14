# 🎯 QUICK START GUIDE - LiveKit Voice Agent

## ✅ Setup Complete!

Your LiveKit Voice Agent project has been successfully set up with:
- ✓ Virtual environment created
- ✓ All dependencies installed
- ✓ Environment template created
- ✓ Project structure ready

## 📝 NEXT STEPS

### Step 1: Configure Your API Keys

Edit the `.env` file and add your credentials:

```bash
# Open .env file
notepad .env
```

You need to add:

#### 🔑 LiveKit Credentials (Required)
1. Go to https://cloud.livekit.io
2. Create a new project or select existing
3. Go to Settings → Keys
4. Copy and paste:
   - `LIVEKIT_URL` (starts with wss://)
   - `LIVEKIT_API_KEY`
   - `LIVEKIT_API_SECRET`

#### 🤖 OpenAI API Key (Required)
1. Go to https://platform.openai.com/api-keys
2. Create a new API key
3. Copy and paste the key (starts with sk-)

### Step 2: Activate Virtual Environment

Every time you work on this project, activate the virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Run the Agent

#### Option A: Basic Voice Agent (Recommended for first run)
```powershell
python livekit_agent_tutorial_part1.py dev
```

Features:
- Basic weather lookup
- Joke telling
- Natural conversation

#### Option B: Advanced Voice Agent
```powershell
python livekit_agent_tutorial_part2.py dev
```

Features:
- Weather with temperature units
- Current time/date
- Reminders
- Calculator
- Categorized jokes

### Step 4: Test the Agent

After running the agent, you'll see:
1. A URL in the terminal (something like `http://localhost:3000`)
2. Open this URL in your browser
3. Allow microphone access
4. Start talking to your voice agent!

## 🗣️ Example Commands

Try saying:
- "Hello, how are you?"
- "What's the weather in New York?"
- "Tell me a joke"
- "What time is it?" (Part 2 only)
- "Calculate 25 times 4" (Part 2 only)

## 🔧 Troubleshooting

### Issue: "Cannot activate virtual environment"
**Solution:** Run PowerShell as Administrator or use:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Issue: "Module not found"
**Solution:** Make sure virtual environment is activated:
```powershell
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Issue: "Connection failed"
**Solution:** 
- Check your `.env` file has correct LiveKit credentials
- Verify LIVEKIT_URL starts with `wss://`
- Ensure your LiveKit project is active

### Issue: "OpenAI API error"
**Solution:**
- Verify your OpenAI API key is correct
- Check you have credits in your OpenAI account
- Ensure the key has proper permissions

## 📚 Project Files

```
voice/
├── livekit_agent_tutorial_part1.py  ← Basic agent
├── livekit_agent_tutorial_part2.py  ← Advanced agent
├── requirements.txt                  ← Dependencies
├── .env                             ← Your API keys (EDIT THIS!)
├── env.example                      ← Template
├── README.md                        ← Full documentation
└── venv/                            ← Virtual environment
```

## 🚀 Production Deployment

When ready to deploy:

```powershell
python livekit_agent_tutorial_part1.py start
```

## 💡 Tips

1. **Start with Part 1**: Get familiar with basic functionality first
2. **Check Logs**: The agent prints helpful debug information
3. **Test Locally**: Use `dev` mode before deploying
4. **Monitor Costs**: Keep an eye on OpenAI API usage
5. **Customize**: Edit the system prompts to change personality

## 🎓 Learning Resources

- [LiveKit Docs](https://docs.livekit.io)
- [LiveKit Agents Guide](https://docs.livekit.io/agents)
- [OpenAI API Docs](https://platform.openai.com/docs)
- [LiveKit Discord](https://livekit.io/discord)

## ⚡ Quick Commands Reference

```powershell
# Activate environment
.\venv\Scripts\Activate.ps1

# Run basic agent
python livekit_agent_tutorial_part1.py dev

# Run advanced agent
python livekit_agent_tutorial_part2.py dev

# Install new package
pip install package-name

# Update dependencies
pip install -r requirements.txt --upgrade

# Deactivate environment
deactivate
```

---

## 🎉 You're Ready!

1. ✅ Edit `.env` with your API keys
2. ✅ Activate virtual environment
3. ✅ Run `python livekit_agent_tutorial_part1.py dev`
4. ✅ Open the URL in your browser
5. ✅ Start talking!

**Need help?** Check the full README.md or visit the LiveKit Discord community.

Happy coding! 🚀
