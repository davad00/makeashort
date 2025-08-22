# makeashort 🎬

An automated tool that analyzes videos using AI and creates engaging short-form content by identifying and stitching together the most interesting segments.

## Features

- 🤖 **AI-Powered Analysis**: Uses Google's Gemini API to analyze video content
- ⭐ **Smart Segment Detection**: Automatically identifies interesting moments
- ✂️ **Automated Editing**: Cuts and stitches segments into short videos
- 🖥️ **User-Friendly GUI**: Easy-to-use graphical interface with drag & drop
- 🎯 **Configurable Settings**: Customize analysis thresholds and segment lengths
- 👀 **Preview Mode**: Analyze videos without creating output files
- 📊 **Real-time Progress**: Visual progress tracking and detailed results
- 💻 **Cross-Platform**: Works on Windows, macOS, and Linux

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Get Google Gemini API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create a new API key (free tier available)
3. Create a `.env` file in the project root:

```bash
GEMINI_API_KEY=your_api_key_here
```

### 3. Install FFmpeg

The tool requires FFmpeg for video processing:

**Windows:**
- Download from [ffmpeg.org](https://ffmpeg.org/download.html)
- Add to your PATH

**macOS:**
```bash
brew install ffmpeg
```

**Linux:**
```bash
sudo apt update && sudo apt install ffmpeg
```

## Usage

### 🖥️ GUI Application (Recommended)

The easiest way to use MakeAShort is through the graphical interface:

**Windows:**
```bash
run_gui.bat
```

**macOS/Linux:**
```bash
./run_gui.sh
```

**Or directly:**
```bash
python gui_app.py
```

### 💻 Command Line Interface

### Create a Short Video

```bash
python main.py create input_video.mp4 --output my_short.mp4
```

### Preview Analysis (No Output)

```bash
python main.py preview input_video.mp4
```

### Advanced Options

```bash
# Custom output name
python main.py create video.mp4 -o highlights.mp4

# Keep individual segments
python main.py create video.mp4 --keep-segments

# Custom analysis interval
python main.py create video.mp4 --analysis-interval 1.0

# Use custom temp directory
python main.py create video.mp4 --temp-dir ./temp
```

## Configuration

Edit `config.py` to customize behavior:

```python
class Config:
    # Analysis settings
    INTERESTING_THRESHOLD = 0.7    # Minimum score for "interesting" content (0.0-1.0)
    MIN_SEGMENT_DURATION = 3       # Minimum segment length (seconds)
    MAX_SEGMENT_DURATION = 30      # Maximum segment length (seconds)
    
    # Processing settings
    FRAME_EXTRACTION_INTERVAL = 2  # Extract frame every N seconds
    MAX_FRAMES_PER_REQUEST = 10    # Frames per AI request
```

## How It Works

1. **Frame Extraction**: Extracts frames from your video at regular intervals
2. **AI Analysis**: Sends frames to Google Gemini for content analysis
3. **Interest Scoring**: AI rates each frame for engagement potential (0.0-1.0)
4. **Segment Detection**: Groups consecutive interesting frames into segments
5. **Video Creation**: Cuts and stitches segments into a final short video

## What Makes Content "Interesting"?

The AI analyzes frames for:
- Visual appeal and composition
- Action or movement
- Emotional content or expressions
- Unique or surprising elements
- Text or graphics that add value
- Overall entertainment or educational value

## Examples

```bash
# Analyze a long tutorial and create highlights
python main.py create long_tutorial.mp4 -o tutorial_highlights.mp4

# Preview what segments would be created
python main.py preview gameplay_video.mp4

# Create short from a presentation with custom settings
python main.py create presentation.mp4 --analysis-interval 3.0 -o key_moments.mp4
```

## Troubleshooting

### Common Issues

**"GEMINI_API_KEY environment variable is required"**
- Make sure you created a `.env` file with your API key

**"Could not open video file"**
- Ensure FFmpeg is installed and in your PATH
- Check that the video file isn't corrupted

**"No interesting segments found"**
- Lower the `INTERESTING_THRESHOLD` in `config.py`
- Try a shorter `analysis_interval` for more detailed analysis

**High API usage**
- Increase `FRAME_EXTRACTION_INTERVAL` to analyze fewer frames
- Reduce `MAX_FRAMES_PER_REQUEST` for smaller batches

## API Costs

Google Gemini free tier includes:
- 15 requests per minute
- 1,500 requests per day
- 1 million tokens per month

For a 10-minute video with default settings (frame every 2 seconds), you'll use approximately 300 frames, which typically stays well within the free tier limits.

## Contributing

Feel free to submit issues and enhancement requests!

## License

This project is open source and available under the MIT License.
