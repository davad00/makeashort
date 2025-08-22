#!/usr/bin/env python3
"""
Simple launcher for the MakeAShort GUI application.
This provides a convenient way to start the GUI with error handling.
"""
import sys
import os

def check_dependencies():
    """Check if required dependencies are installed."""
    missing_deps = []
    
    try:
        import tkinter
    except ImportError:
        missing_deps.append("tkinter (usually comes with Python)")
    
    try:
        import google.generativeai
    except ImportError:
        missing_deps.append("google-generativeai")
    
    try:
        import cv2
    except ImportError:
        missing_deps.append("opencv-python")
        
    try:
        import moviepy
    except ImportError:
        missing_deps.append("moviepy")
    
    if missing_deps:
        print("Missing required dependencies:")
        for dep in missing_deps:
            print(f"   - {dep}")
        print("\nInstall them with: pip install -r requirements.txt")
        return False
    
    return True

def check_api_key():
    """Check if API key is configured."""
    try:
        from config import Config
        Config.validate()
        return True
    except ValueError as e:
        print(f"Configuration issue: {e}")
        print("\nCreate a .env file with your Google Gemini API key:")
        print("   GEMINI_API_KEY=your_api_key_here")
        print("\nGet a free API key at: https://makersuite.google.com/app/apikey")
        return False

def main():
    """Launch the GUI application with proper error handling."""
    # Use ASCII-safe messages for Windows compatibility
    print("Starting MakeAShort GUI...")
    
    # Check dependencies
    if not check_dependencies():
        input("\nPress Enter to exit...")
        return 1
    
    # Check API configuration (warn but don't block)
    if not check_api_key():
        response = input("\nWould you like to continue anyway? (y/N): ")
        if response.lower() != 'y':
            return 1
        print("\nNote: You'll need to configure the API key before using the tool.")
    
    try:
        # Import and run GUI
        from gui_app import main as run_gui
        print("All checks passed! Launching GUI...")
        run_gui()
        
    except Exception as e:
        print(f"\nError launching GUI: {e}")
        print("\nTroubleshooting:")
        print("1. Make sure all dependencies are installed: pip install -r requirements.txt")
        print("2. Check that your Python installation includes tkinter")
        print("3. Verify your .env file contains a valid GEMINI_API_KEY")
        input("\nPress Enter to exit...")
        return 1
    
    return 0

if __name__ == '__main__':
    sys.exit(main())
