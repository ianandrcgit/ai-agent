import sys
import os

def check_setup():
    print("🚀 AI Agent Dev Environment Check")
    print(f"Python Version: {sys.version}")
    print(f"Current Directory: {os.getcwd()}")
    print("✅ System Ready for Phase 1")

if __name__ == "__main__":
    check_setup()