"""
LiveKit Voice Agent - Part 1: Basic Setup
A simple voice assistant using LiveKit, OpenAI, and Silero VAD
"""

import asyncio
import logging
from typing import Annotated
from dotenv import load_dotenv
import os

from livekit import agents, rtc
from livekit.agents import JobContext, WorkerOptions, cli, tokenize, tts
from livekit.agents.llm import ChatContext, ChatMessage
from livekit.agents.voice_assistant import VoiceAssistant
from livekit.plugins import openai, silero

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AssistantFunction(agents.llm.FunctionContext):
    """Custom functions that the voice assistant can call"""
    
    @agents.llm.ai_callable(
        description="Get the current weather for a location"
    )
    async def get_weather(
        self,
        location: Annotated[str, "The city and state, e.g. San Francisco, CA"],
    ):
        """Simulated weather function"""
        logger.info(f"Getting weather for {location}")
        # In a real implementation, you would call a weather API here
        return f"The weather in {location} is sunny and 72°F (22°C)"
    
    @agents.llm.ai_callable(
        description="Tell a joke to make the user laugh"
    )
    async def tell_joke(self):
        """Tell a random joke"""
        jokes = [
            "Why don't scientists trust atoms? Because they make up everything!",
            "Why did the scarecrow win an award? He was outstanding in his field!",
            "What do you call a bear with no teeth? A gummy bear!",
        ]
        import random
        return random.choice(jokes)


async def entrypoint(ctx: JobContext):
    """Main entry point for the voice agent"""
    
    logger.info(f"Starting voice agent for room: {ctx.room.name}")
    
    # Initialize the chat context with system prompt
    initial_ctx = ChatContext(
        messages=[
            ChatMessage(
                role="system",
                content=(
                    "You are a helpful voice assistant powered by LiveKit. "
                    "Your interface is voice-based, so keep your responses concise and conversational. "
                    "Be friendly, helpful, and engaging. "
                    "You can check the weather and tell jokes when asked."
                ),
            )
        ]
    )
    
    # Connect to the room
    await ctx.connect()
    logger.info("Connected to room")
    
    # Create the voice assistant
    assistant = VoiceAssistant(
        vad=silero.VAD.load(),  # Voice Activity Detection
        stt=openai.STT(),  # Speech-to-Text
        llm=openai.LLM(model="gpt-4"),  # Language Model
        tts=openai.TTS(voice="alloy"),  # Text-to-Speech
        fnc_ctx=AssistantFunction(),  # Custom functions
        chat_ctx=initial_ctx,  # Initial chat context
    )
    
    # Start the assistant
    assistant.start(ctx.room)
    logger.info("Voice assistant started")
    
    # Greet the user when they join
    await asyncio.sleep(1)  # Small delay to ensure connection is stable
    await assistant.say("Hello! I'm your voice assistant. How can I help you today?", allow_interruptions=True)
    
    # Keep the agent running
    logger.info("Agent is ready and waiting for user input")


def main():
    """Run the agent"""
    cli.run_app(
        WorkerOptions(
            entrypoint_fnc=entrypoint,
            agent_name=os.getenv("AGENT_NAME", "VoiceAssistant"),
        )
    )


if __name__ == "__main__":
    main()
