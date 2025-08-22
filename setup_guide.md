# Quick Setup Guide

## For Windows Users
👉 **See `WINDOWS_SETUP.md` for Windows-specific instructions and troubleshooting**

## 1. Install Dependencies
```bash
pip install -r requirements.txt
```

**Windows users:**
```cmd
py -m pip install -r requirements.txt
```

## 2. Get Google Gemini API Key
1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Click "Create API Key" (free tier available)
3. Copy your API key

## 3. Create .env File
Create a file named `.env` in this directory with:
```
GEMINI_API_KEY=paste_your_api_key_here
```

## 4. Test with a Sample Video

**Windows (recommended):**
```cmd
run_gui.bat
```

**Command line:**
```bash
# Preview what segments would be created (no output file)
python main.py preview your_video.mp4

# Create a short video
python main.py create your_video.mp4 --output short_video.mp4
```

**Windows command line:**
```cmd
py main.py preview your_video.mp4
py main.py create your_video.mp4 --output short_video.mp4
```

## 5. Customize Settings (Optional)
Edit `config.py` to adjust:
- `INTERESTING_THRESHOLD` - How picky the AI is (0.7 = strict, 0.5 = lenient)
- `MIN_SEGMENT_DURATION` - Minimum clip length
- `MAX_SEGMENT_DURATION` - Maximum clip length

## Example Commands
```bash
# Basic usage
python main.py create input.mp4

# Custom output name
python main.py create input.mp4 -o highlights.mp4

# Keep individual segments for review
python main.py create input.mp4 --keep-segments

# More detailed analysis (slower but more accurate)
python main.py create input.mp4 --analysis-interval 1.0
```

That's it! Your automated short video creator is ready to use! 🎬
