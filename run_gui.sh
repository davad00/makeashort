#!/bin/bash
echo "🎬 MakeAShort - AI Video Analysis Tool"
echo "====================================="
echo

# Change to script directory
cd "$(dirname "$0")"

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    if ! command -v python &> /dev/null; then
        echo "❌ Python is not installed or not in PATH"
        echo
        echo "Please install Python 3.7+ and try again"
        exit 1
    else
        PYTHON_CMD="python"
    fi
else
    PYTHON_CMD="python3"
fi

# Run the launcher
$PYTHON_CMD launch_gui.py

# Check exit status
if [ $? -ne 0 ]; then
    echo
    echo "❌ Application ended with an error"
    read -p "Press Enter to continue..."
fi
