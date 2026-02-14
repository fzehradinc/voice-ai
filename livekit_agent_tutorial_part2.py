"""
LiveKit Voice Agent - Part 2: Advanced Features
Enhanced voice assistant with more capabilities and better error handling
"""

import asyncio
import logging
from typing import Annotated
from dotenv import load_dotenv
import os
from datetime import datetime

from livekit import agents, rtc
from livekit.agents import JobContext, WorkerOptions, cli, tokenize, tts
from livekit.agents.llm import ChatContext, ChatMessage
from livekit.agents.voice_assistant import VoiceAssistant
from livekit.plugins import openai, silero

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=getattr(logging, os.getenv("LOG_LEVEL", "INFO")),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class AdvancedAssistantFunction(agents.llm.FunctionContext):
    """Advanced functions for the voice assistant"""
    
    def __init__(self):
        super().__init__()
        self.conversation_history = []
    
    @agents.llm.ai_callable(
        description="Get the current weather for a location with detailed information"
    )
    async def get_weather(
        self,
        location: Annotated[str, "The city and state, e.g. San Francisco, CA"],
        units: Annotated[str, "Temperature units: celsius or fahrenheit"] = "fahrenheit"
    ):
        """Enhanced weather function with units support"""
        logger.info(f"Getting weather for {location} in {units}")
        
        # Simulated weather data
        temp_f = 72
        temp_c = round((temp_f - 32) * 5/9, 1)
        
        temp = temp_c if units.lower() == "celsius" else temp_f
        unit_symbol = "°C" if units.lower() == "celsius" else "°F"
        
        return (
            f"The weather in {location} is sunny with a temperature of {temp}{unit_symbol}. "
            f"Humidity is at 65% with light winds from the west at 10 mph."
        )
    
    @agents.llm.ai_callable(
        description="Get the current time and date"
    )
    async def get_current_time(
        self,
        timezone: Annotated[str, "Timezone (e.g., 'UTC', 'EST', 'PST')"] = "local"
    ):
        """Get current time"""
        now = datetime.now()
        return f"The current time is {now.strftime('%I:%M %p')} on {now.strftime('%A, %B %d, %Y')}"
    
    @agents.llm.ai_callable(
        description="Set a reminder for the user"
    )
    async def set_reminder(
        self,
        task: Annotated[str, "What to remind about"],
        time: Annotated[str, "When to remind (e.g., '5 minutes', 'tomorrow at 3pm')"]
    ):
        """Set a reminder (simulated)"""
        logger.info(f"Setting reminder: {task} at {time}")
        return f"I've set a reminder to {task} {time}. I'll notify you when it's time!"
    
    @agents.llm.ai_callable(
        description="Calculate a mathematical expression"
    )
    async def calculate(
        self,
        expression: Annotated[str, "Mathematical expression to evaluate (e.g., '2 + 2', '10 * 5')"]
    ):
        """Safe calculator function"""
        try:
            # Safe evaluation - only allow basic math operations
            allowed_chars = set('0123456789+-*/(). ')
            if not all(c in allowed_chars for c in expression):
                return "Sorry, I can only calculate basic mathematical expressions."
            
            result = eval(expression, {"__builtins__": {}}, {})
            return f"The result of {expression} is {result}"
        except Exception as e:
            logger.error(f"Calculation error: {e}")
            return "Sorry, I couldn't calculate that expression."
    
    @agents.llm.ai_callable(
        description="Tell a joke from a specific category"
    )
    async def tell_joke(
        self,
        category: Annotated[str, "Joke category: 'programming', 'science', 'general'"] = "general"
    ):
        """Tell a categorized joke"""
        jokes = {
            "programming": [
                "Why do programmers prefer dark mode? Because light attracts bugs!",
                "How many programmers does it take to change a light bulb? None, that's a hardware problem!",
            ],
            "science": [
                "Why don't scientists trust atoms? Because they make up everything!",
                "What did the thermometer say to the graduated cylinder? You may have graduated, but I have more degrees!",
            ],
            "general": [
                "Why did the scarecrow win an award? He was outstanding in his field!",
                "What do you call a bear with no teeth? A gummy bear!",
            ]
        }
        
        import random
        category = category.lower()
        if category not in jokes:
            category = "general"
        
        return random.choice(jokes[category])


async def entrypoint(ctx: JobContext):
    """Enhanced entry point with better error handling"""
    
    logger.info(f"Starting advanced voice agent for room: {ctx.room.name}")
    
    # Enhanced system prompt
    initial_ctx = ChatContext(
        messages=[
            ChatMessage(
                role="system",
                content=(
                    "You are an advanced AI voice assistant powered by LiveKit and OpenAI. "
                    "Your name is Alex, and you communicate through voice. "
                    "\n\nCapabilities:\n"
                    "- Check weather with temperature units\n"
                    "- Tell the current time and date\n"
                    "- Set reminders\n"
                    "- Perform calculations\n"
                    "- Tell jokes from different categories\n"
                    "\n\nGuidelines:\n"
                    "- Keep responses concise and conversational for voice interaction\n"
                    "- Be friendly, helpful, and engaging\n"
                    "- If you don't understand, politely ask for clarification\n"
                    "- Use natural speech patterns, avoid overly formal language\n"
                    "- When performing actions, confirm what you're doing"
                ),
            )
        ]
    )
    
    try:
        # Connect to the room
        await ctx.connect()
        logger.info("Connected to room successfully")
        
        # Create the enhanced voice assistant
        assistant = VoiceAssistant(
            vad=silero.VAD.load(),
            stt=openai.STT(model="whisper-1"),
            llm=openai.LLM(
                model="gpt-4",
                temperature=0.7,
            ),
            tts=openai.TTS(
                voice="alloy",
                speed=1.0,
            ),
            fnc_ctx=AdvancedAssistantFunction(),
            chat_ctx=initial_ctx,
        )
        
        # Start the assistant
        assistant.start(ctx.room)
        logger.info("Advanced voice assistant started successfully")
        
        # Welcome message
        await asyncio.sleep(1)
        await assistant.say(
            "Hello! I'm Alex, your AI voice assistant. "
            "I can help you with weather, time, reminders, calculations, and even tell you jokes. "
            "What would you like to do?",
            allow_interruptions=True
        )
        
        logger.info("Agent is ready for interaction")
        
    except Exception as e:
        logger.error(f"Error in agent entrypoint: {e}", exc_info=True)
        raise


def main():
    """Run the advanced agent"""
    cli.run_app(
        WorkerOptions(
            entrypoint_fnc=entrypoint,
            agent_name=os.getenv("AGENT_NAME", "AdvancedVoiceAssistant"),
        )
    )


if __name__ == "__main__":
    main()
