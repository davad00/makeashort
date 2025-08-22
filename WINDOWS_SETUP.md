# Windows Setup Guide

## Quick Start
1. Double-click `run_gui.bat` to launch the application
2. Or run manually: `py launch_gui.py`

## Fixed Issues
✅ **Unicode encoding errors** - Removed emojis for Windows compatibility  
✅ **Dependencies** - All packages installed correctly  
✅ **Python launcher** - Using `py` command for Windows  

## Common Windows Issues & Solutions

### Issue: "Python is not installed or not in PATH"
**Solution:**
1. Install Python from [python.org](https://www.python.org/downloads/)
2. **IMPORTANT**: Check "Add Python to PATH" during installation
3. Restart Command Prompt and try again

### Issue: "'py' is not recognized as an internal or external command"
**Solutions:**
1. Use `python` instead of `py` in the batch file
2. Or reinstall Python with PATH option checked

### Issue: "No module named 'moviepy.editor'"
**Solution:**
```cmd
py -m pip install moviepy==1.0.3 --force-reinstall
py -m pip install -r requirements.txt
```

**Note**: If you see this error, it's usually due to MoviePy version conflicts. The specific version 1.0.3 works best with this tool.

### Issue: "GEMINI_API_KEY environment variable is required"
**Solution:**
1. Create a file named `.env` in the project folder
2. Add your API key: `GEMINI_API_KEY=your_api_key_here`
3. Get free API key at: https://makersuite.google.com/app/apikey

### Issue: Character encoding problems in Command Prompt
**Solutions:**
1. The launcher now uses ASCII-only characters
2. Or use PowerShell instead: `powershell` then `py launch_gui.py`
3. Or run directly: `py gui_app.py`

### Issue: "FFmpeg not found" when processing videos
**Solutions:**
1. Download FFmpeg from [ffmpeg.org/download.html](https://ffmpeg.org/download.html)
2. Extract to `C:\ffmpeg\`
3. Add `C:\ffmpeg\bin` to your PATH:
   - Windows 10/11: Settings → System → About → Advanced system settings
   - Environment Variables → System variables → PATH → Edit → New
   - Add: `C:\ffmpeg\bin`
   - Click OK and restart Command Prompt

### Issue: GUI doesn't open
**Troubleshooting:**
1. Check if tkinter is installed: `py -c "import tkinter; print('tkinter OK')"`
2. If missing, reinstall Python with "tcl/tk and IDLE" option checked
3. Try running: `py -c "import tkinter; tkinter.Tk().mainloop()"`

### Issue: Slow processing or API errors
**Solutions:**
1. Check internet connection (needs to reach Google API)
2. Verify API key is correct in `.env` file
3. Check if you've exceeded free tier limits
4. Increase analysis interval in GUI settings

## Performance Tips for Windows

### For Better Performance:
- Close other programs while processing videos
- Use SSD storage for temporary files
- Process shorter videos first (2-5 minutes)
- Increase analysis interval for longer videos

### For Large Videos:
- Use preview mode first to test settings
- Consider splitting large videos into chunks
- Monitor RAM usage (Task Manager)

## File Associations

To make `.mp4` files open with MakeAShort:
1. Right-click on an MP4 file
2. Choose "Open with" → "Choose another app"
3. Browse to `run_gui.bat`
4. Check "Always use this app"

## Antivirus Issues

Some antivirus software may flag Python executables:
1. Add the project folder to antivirus exclusions
2. Or add Python installation folder to exclusions
3. Common paths: `C:\Users\[Username]\AppData\Local\Programs\Python\`

## Command Line Tips

**Open Command Prompt in project folder:**
1. Hold Shift + Right-click in the folder
2. Choose "Open PowerShell window here" or "Open command window here"
3. Run: `py launch_gui.py`

**Check Python installation:**
```cmd
py --version
py -m pip --version
```

**Update packages:**
```cmd
py -m pip install --upgrade pip
py -m pip install -r requirements.txt --upgrade
```

## Still Having Issues?

1. Check the main `README.md` for general troubleshooting
2. Try the command line version: `py main.py preview your_video.mp4`
3. Check Windows Event Viewer for detailed error messages
4. Run with verbose output: `py launch_gui.py 2>&1 | more`

## Working Configuration

If everything is working, you should see:
```
MakeAShort - AI Video Analysis Tool
===================================

Starting MakeAShort GUI...
All checks passed! Launching GUI...
```

Then the GUI window opens with file selection, settings, and analysis options.
