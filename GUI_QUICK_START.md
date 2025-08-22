# 🎬 GUI Quick Start Guide

## Launch the Application

### Windows
Double-click `run_gui.bat` or run in terminal:
```cmd
run_gui.bat
```

### macOS/Linux
Double-click `run_gui.sh` or run in terminal:
```bash
./run_gui.sh
```

## Using the GUI

### 1. File Selection
- **Input Video**: Click "Browse" to select your video file
- **Output Video**: Choose where to save the short video (auto-filled)

### 2. Adjust Settings
- **Analysis Interval**: How often to analyze frames (2s = every 2 seconds)
- **Interest Threshold**: How picky the AI is (0.7 = strict, 0.5 = lenient)
- **Segment Duration**: Min/max length of clips in the final video
- **Keep Segments**: Check to save individual clips

### 3. Preview or Create
- **👀 Preview Analysis**: See what segments would be created (no video output)
- **🎬 Create Short Video**: Generate the final short video

### 4. Monitor Progress
- Watch the progress bar and status updates
- View detailed results in the bottom panel
- Stop processing anytime with the Stop button

## Tips for Best Results

### 🎯 Content Types That Work Well
- **Tutorials/Presentations**: Highlights key explanations
- **Gaming Videos**: Captures exciting moments
- **Vlogs/Interviews**: Finds engaging conversations
- **Sports/Action**: Identifies high-energy scenes

### ⚙️ Settings Optimization

**For Action-Heavy Content:**
- Lower analysis interval (1.0s)
- Lower interest threshold (0.5-0.6)
- Shorter max segments (15-20s)

**For Educational Content:**
- Higher analysis interval (3.0s)
- Higher interest threshold (0.7-0.8)
- Longer max segments (30-45s)

**For Long Videos (>30min):**
- Higher analysis interval (5.0s)
- Moderate threshold (0.6-0.7)
- Keep segments checked for review

### 🚀 Workflow Recommendations

1. **First Run**: Use Preview mode to see what the AI finds interesting
2. **Adjust Settings**: Based on preview results, tweak thresholds
3. **Create Video**: Generate your short compilation
4. **Review & Refine**: Watch the result and adjust settings for next time

## Troubleshooting

### ❌ Common Issues

**"No interesting segments found"**
- Lower the interest threshold (try 0.5)
- Reduce analysis interval for more detailed analysis
- Check if your video has visual variety

**"Analysis taking too long"**
- Increase analysis interval (try 5.0s)
- Use shorter videos for testing
- Check your internet connection (API calls)

**"API key error"**
- Make sure you created a `.env` file
- Verify your API key is correct
- Check you haven't exceeded free tier limits

**"Video won't load"**
- Ensure video file isn't corrupted
- Try a different video format (MP4 recommended)
- Check file path doesn't contain special characters

### 💡 Pro Tips

- **Start Small**: Test with 2-3 minute videos first
- **Preview First**: Always preview before creating to save time
- **Batch Processing**: Use similar settings for videos of the same type
- **Backup Originals**: Keep your original videos safe
- **Experiment**: Try different thresholds for different content types

## API Usage & Costs

**Free Tier Limits:**
- 15 requests per minute
- 1,500 requests per day
- 1 million tokens per month

**Typical Usage:**
- 10-minute video ≈ 300 frames ≈ 60 API calls
- 1-hour video ≈ 1,800 frames ≈ 360 API calls

**Cost Management:**
- Increase analysis interval to reduce API calls
- Use preview mode to test settings
- Process shorter clips when experimenting

## Keyboard Shortcuts

- **Ctrl+O** (Cmd+O on Mac): Open input video
- **Ctrl+S** (Cmd+S on Mac): Set output location
- **Ctrl+P** (Cmd+P on Mac): Preview analysis
- **Ctrl+R** (Cmd+R on Mac): Create video
- **Escape**: Stop processing

---

Need help? Check the main README.md for detailed documentation and troubleshooting!
