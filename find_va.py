import livekit.agents
import pkgutil

print(f"livekit.agents path: {livekit.agents.__path__}")

def find_voice_assistant():
    try:
        from livekit.agents.voice_assistant import VoiceAssistant
        print("FOUND: livekit.agents.voice_assistant.VoiceAssistant")
        return
    except ImportError as e:
        print(f"Not in livekit.agents.voice_assistant: {e}")

    try:
        from livekit.agents.pipeline import VoiceAssistant
        print("FOUND: livekit.agents.pipeline.VoiceAssistant")
        return
    except ImportError as e:
        print(f"Not in livekit.agents.pipeline: {e}")
        
    try:
        from livekit.agents import VoiceAssistant
        print("FOUND: livekit.agents.VoiceAssistant")
        return
    except ImportError as e:
        print(f"Not in livekit.agents: {e}")

    # List submodules
    print("\nSubmodules of livekit.agents:")
    for loader, module_name, is_pkg in pkgutil.walk_packages(livekit.agents.__path__):
        print(f"- {module_name}")

find_voice_assistant()
