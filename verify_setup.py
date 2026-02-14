"""
Test script to verify LiveKit Voice Agent setup
Run this to check if everything is configured correctly
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Colors for terminal output
class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    END = '\033[0m'
    BOLD = '\033[1m'

def print_success(msg):
    print(f"{Colors.GREEN}✓{Colors.END} {msg}")

def print_error(msg):
    print(f"{Colors.RED}✗{Colors.END} {msg}")

def print_warning(msg):
    print(f"{Colors.YELLOW}⚠{Colors.END} {msg}")

def print_info(msg):
    print(f"{Colors.BLUE}ℹ{Colors.END} {msg}")

def print_header(msg):
    print(f"\n{Colors.BOLD}{Colors.BLUE}{msg}{Colors.END}")
    print("=" * len(msg))

def check_python_version():
    """Check if Python version is compatible"""
    print_header("Checking Python Version")
    version = sys.version_info
    version_str = f"{version.major}.{version.minor}.{version.micro}"
    
    if version.major == 3 and version.minor >= 8:
        print_success(f"Python {version_str} (Compatible)")
        return True
    else:
        print_error(f"Python {version_str} (Requires Python 3.8+)")
        return False

def check_virtual_environment():
    """Check if running in virtual environment"""
    print_header("Checking Virtual Environment")
    
    if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print_success("Running in virtual environment")
        return True
    else:
        print_warning("Not running in virtual environment")
        print_info("Activate with: .\\venv\\Scripts\\Activate.ps1")
        return False

def check_dependencies():
    """Check if required packages are installed"""
    print_header("Checking Dependencies")
    
    required_packages = {
        'livekit': 'livekit-agents',
        'openai': 'openai',
        'dotenv': 'python-dotenv',
        'httpx': 'httpx',
        'aiohttp': 'aiohttp',
    }
    
    all_installed = True
    for module, package in required_packages.items():
        try:
            __import__(module)
            print_success(f"{package} installed")
        except ImportError:
            print_error(f"{package} not installed")
            all_installed = False
    
    if not all_installed:
        print_info("Install with: pip install -r requirements.txt")
    
    return all_installed

def check_env_file():
    """Check if .env file exists and has required variables"""
    print_header("Checking Environment Configuration")
    
    env_path = Path('.env')
    if not env_path.exists():
        print_error(".env file not found")
        print_info("Create from template: copy env.example .env")
        return False
    
    print_success(".env file exists")
    
    # Load environment variables
    load_dotenv()
    
    required_vars = {
        'LIVEKIT_URL': 'LiveKit WebSocket URL',
        'LIVEKIT_API_KEY': 'LiveKit API Key',
        'LIVEKIT_API_SECRET': 'LiveKit API Secret',
    }
    
    # OpenAI is only required if FAL_KEY is NOT set
    fal_key = os.getenv('FAL_KEY')
    if not fal_key or fal_key.startswith('your-'):
        required_vars['OPENAI_API_KEY'] = 'OpenAI API Key'
    
    optional_vars = {
        'FAL_KEY': 'Fal.ai API Key (Optional, but recommended for Part 3)',
        'AGENT_NAME': 'Agent Name (Optional)',
    }
    
    if fal_key:
        optional_vars['OPENAI_API_KEY'] = 'OpenAI API Key (Optional when using FAL)'
    
    all_configured = True
    
    print("\nRequired Variables:")
    for var, description in required_vars.items():
        value = os.getenv(var)
        if value and value != f'your-{var.lower().replace("_", "-")}-here' and not value.startswith('your-'):
            print_success(f"{var}: Configured")
        else:
            print_error(f"{var}: Not configured")
            all_configured = False
    
    print("\nOptional Variables:")
    for var, description in optional_vars.items():
        if var in required_vars: continue # Skip if already checked as required
        value = os.getenv(var)
        if value and not value.startswith('your-'):
            print_success(f"{var}: Configured")
        else:
            print_info(f"{var}: Not configured ({description})")
    
    # Validate LiveKit URL format
    livekit_url = os.getenv('LIVEKIT_URL', '')
    if livekit_url and not livekit_url.startswith('wss://'):
        print_warning("LIVEKIT_URL should start with 'wss://'")
        all_configured = False
    
    # Validate OpenAI key format (only if provided)
    openai_key = os.getenv('OPENAI_API_KEY', '')
    if openai_key and not openai_key.startswith('sk-') and not openai_key.startswith('your-'):
        print_warning("OPENAI_API_KEY should normally start with 'sk-'")
    
    return all_configured

def check_project_files():
    """Check if all required project files exist"""
    print_header("Checking Project Files")
    
    required_files = [
        'livekit_agent_tutorial_part1.py',
        'livekit_agent_tutorial_part2.py',
        'requirements.txt',
        'README.md',
    ]
    
    all_exist = True
    for file in required_files:
        if Path(file).exists():
            print_success(f"{file}")
        else:
            print_error(f"{file} not found")
            all_exist = False
    
    return all_exist

def print_summary(results):
    """Print summary of all checks"""
    print_header("Summary")
    
    all_passed = all(results.values())
    
    for check, passed in results.items():
        if passed:
            print_success(check)
        else:
            print_error(check)
    
    print("\n" + "=" * 50)
    if all_passed:
        print(f"{Colors.GREEN}{Colors.BOLD}✓ All checks passed! Ready to run the agent.{Colors.END}")
        print(f"\n{Colors.BLUE}Next step:{Colors.END}")
        print("  python livekit_agent_tutorial_part1.py dev")
    else:
        print(f"{Colors.RED}{Colors.BOLD}✗ Some checks failed. Please fix the issues above.{Colors.END}")
        print(f"\n{Colors.BLUE}See QUICKSTART.md for detailed setup instructions.{Colors.END}")

def main():
    """Run all verification checks"""
    print(f"{Colors.BOLD}{Colors.BLUE}")
    print("╔════════════════════════════════════════════════╗")
    print("║   LiveKit Voice Agent - Setup Verification    ║")
    print("╚════════════════════════════════════════════════╝")
    print(Colors.END)
    
    results = {
        "Python Version": check_python_version(),
        "Virtual Environment": check_virtual_environment(),
        "Dependencies": check_dependencies(),
        "Environment Configuration": check_env_file(),
        "Project Files": check_project_files(),
    }
    
    print_summary(results)
    
    return 0 if all(results.values()) else 1

if __name__ == "__main__":
    sys.exit(main())
