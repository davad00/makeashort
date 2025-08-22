#!/usr/bin/env python3
"""
GUI Application for Automated Video Analysis and Short Creation Tool

A user-friendly graphical interface for analyzing videos and creating short compilations.
"""
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import threading
import os
import tempfile
from typing import List, Dict, Tuple
import queue

from video_processor import VideoProcessor
from ai_analyzer import VideoAnalyzer
from config import Config


class VideoAnalysisGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("MakeAShort - AI Video Analysis Tool 🎬")
        self.root.geometry("900x700")
        self.root.configure(bg='#f0f0f0')
        
        # Variables
        self.input_video_path = tk.StringVar()
        self.output_video_path = tk.StringVar(value="output_short.mp4")
        self.analysis_interval = tk.DoubleVar(value=2.0)
        self.interesting_threshold = tk.DoubleVar(value=0.7)
        self.min_segment_duration = tk.DoubleVar(value=3.0)
        self.max_segment_duration = tk.DoubleVar(value=30.0)
        self.keep_segments = tk.BooleanVar(value=False)
        
        # Processing state
        self.is_processing = False
        self.current_processor = None
        self.current_analyzer = None
        self.analysis_results = []
        self.segments = []
        
        # Queue for thread communication
        self.message_queue = queue.Queue()
        
        self.create_widgets()
        self.check_queue()
        
    def create_widgets(self):
        """Create and layout all GUI widgets."""
        # Main container with padding
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="🎬 MakeAShort - AI Video Analysis", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # File Selection Section
        self.create_file_section(main_frame, row=1)
        
        # Settings Section
        self.create_settings_section(main_frame, row=2)
        
        # Action Buttons Section
        self.create_action_section(main_frame, row=3)
        
        # Progress Section
        self.create_progress_section(main_frame, row=4)
        
        # Results Section
        self.create_results_section(main_frame, row=5)
        
    def create_file_section(self, parent, row):
        """Create file selection section."""
        # File selection frame
        file_frame = ttk.LabelFrame(parent, text="📁 File Selection", padding="10")
        file_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        file_frame.columnconfigure(1, weight=1)
        
        # Input video
        ttk.Label(file_frame, text="Input Video:").grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        input_entry = ttk.Entry(file_frame, textvariable=self.input_video_path, width=50)
        input_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(10, 5), pady=(0, 5))
        ttk.Button(file_frame, text="Browse", 
                  command=self.browse_input_file).grid(row=0, column=2, pady=(0, 5))
        
        # Output video
        ttk.Label(file_frame, text="Output Video:").grid(row=1, column=0, sticky=tk.W)
        output_entry = ttk.Entry(file_frame, textvariable=self.output_video_path, width=50)
        output_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(10, 5))
        ttk.Button(file_frame, text="Browse", 
                  command=self.browse_output_file).grid(row=1, column=2)
        
    def create_settings_section(self, parent, row):
        """Create settings configuration section."""
        settings_frame = ttk.LabelFrame(parent, text="⚙️ Analysis Settings", padding="10")
        settings_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        settings_frame.columnconfigure(1, weight=1)
        
        # Analysis interval
        ttk.Label(settings_frame, text="Analysis Interval (seconds):").grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        interval_frame = ttk.Frame(settings_frame)
        interval_frame.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=(0, 5))
        ttk.Scale(interval_frame, from_=0.5, to=10.0, variable=self.analysis_interval, 
                 orient=tk.HORIZONTAL).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Label(interval_frame, textvariable=self.analysis_interval, 
                 width=8).pack(side=tk.RIGHT, padx=(5, 0))
        
        # Interest threshold
        ttk.Label(settings_frame, text="Interest Threshold:").grid(row=1, column=0, sticky=tk.W, pady=(0, 5))
        threshold_frame = ttk.Frame(settings_frame)
        threshold_frame.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=(0, 5))
        ttk.Scale(threshold_frame, from_=0.1, to=1.0, variable=self.interesting_threshold, 
                 orient=tk.HORIZONTAL).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Label(threshold_frame, textvariable=self.interesting_threshold, 
                 width=8).pack(side=tk.RIGHT, padx=(5, 0))
        
        # Segment duration
        ttk.Label(settings_frame, text="Min Segment Duration (s):").grid(row=2, column=0, sticky=tk.W, pady=(0, 5))
        min_dur_frame = ttk.Frame(settings_frame)
        min_dur_frame.grid(row=2, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=(0, 5))
        ttk.Scale(min_dur_frame, from_=1.0, to=10.0, variable=self.min_segment_duration, 
                 orient=tk.HORIZONTAL).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Label(min_dur_frame, textvariable=self.min_segment_duration, 
                 width=8).pack(side=tk.RIGHT, padx=(5, 0))
        
        ttk.Label(settings_frame, text="Max Segment Duration (s):").grid(row=3, column=0, sticky=tk.W, pady=(0, 5))
        max_dur_frame = ttk.Frame(settings_frame)
        max_dur_frame.grid(row=3, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=(0, 5))
        ttk.Scale(max_dur_frame, from_=10.0, to=120.0, variable=self.max_segment_duration, 
                 orient=tk.HORIZONTAL).pack(side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Label(max_dur_frame, textvariable=self.max_segment_duration, 
                 width=8).pack(side=tk.RIGHT, padx=(5, 0))
        
        # Keep segments checkbox
        ttk.Checkbutton(settings_frame, text="Keep individual segments after processing", 
                       variable=self.keep_segments).grid(row=4, column=0, columnspan=2, 
                                                         sticky=tk.W, pady=(10, 0))
        
    def create_action_section(self, parent, row):
        """Create action buttons section."""
        action_frame = ttk.Frame(parent)
        action_frame.grid(row=row, column=0, columnspan=3, pady=(0, 10))
        
        # Buttons
        self.preview_btn = ttk.Button(action_frame, text="👀 Preview Analysis", 
                                     command=self.preview_analysis, style='Accent.TButton')
        self.preview_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.create_btn = ttk.Button(action_frame, text="🎬 Create Short Video", 
                                    command=self.create_short_video, style='Accent.TButton')
        self.create_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.stop_btn = ttk.Button(action_frame, text="⏹️ Stop", 
                                  command=self.stop_processing, state='disabled')
        self.stop_btn.pack(side=tk.LEFT)
        
    def create_progress_section(self, parent, row):
        """Create progress tracking section."""
        progress_frame = ttk.LabelFrame(parent, text="📊 Progress", padding="10")
        progress_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        progress_frame.columnconfigure(0, weight=1)
        
        # Status label
        self.status_label = ttk.Label(progress_frame, text="Ready to analyze video")
        self.status_label.grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        
        # Progress bar
        self.progress_bar = ttk.Progressbar(progress_frame, mode='indeterminate')
        self.progress_bar.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 5))
        
        # Current step
        self.step_label = ttk.Label(progress_frame, text="", font=('Arial', 9, 'italic'))
        self.step_label.grid(row=2, column=0, sticky=tk.W)
        
    def create_results_section(self, parent, row):
        """Create results display section."""
        results_frame = ttk.LabelFrame(parent, text="📋 Results", padding="10")
        results_frame.grid(row=row, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)
        parent.rowconfigure(row, weight=1)
        
        # Results text area
        self.results_text = scrolledtext.ScrolledText(results_frame, height=12, width=80)
        self.results_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Insert initial text
        self.results_text.insert(tk.END, "Welcome to MakeAShort! 🎬\n\n")
        self.results_text.insert(tk.END, "Instructions:\n")
        self.results_text.insert(tk.END, "1. Select an input video file\n")
        self.results_text.insert(tk.END, "2. Choose output location (optional)\n") 
        self.results_text.insert(tk.END, "3. Adjust analysis settings if needed\n")
        self.results_text.insert(tk.END, "4. Click 'Preview Analysis' to see what segments would be created\n")
        self.results_text.insert(tk.END, "5. Click 'Create Short Video' to generate the final video\n\n")
        self.results_text.insert(tk.END, "Note: You'll need a Google Gemini API key in your .env file\n")
        self.results_text.insert(tk.END, "Get one free at: https://makersuite.google.com/app/apikey\n")
        
    def browse_input_file(self):
        """Open file dialog to select input video."""
        filename = filedialog.askopenfilename(
            title="Select Input Video",
            filetypes=[
                ("Video files", "*.mp4 *.avi *.mov *.mkv *.wmv *.flv"),
                ("All files", "*.*")
            ]
        )
        if filename:
            self.input_video_path.set(filename)
            # Auto-generate output filename
            base_name = os.path.splitext(os.path.basename(filename))[0]
            output_name = f"{base_name}_short.mp4"
            self.output_video_path.set(output_name)
            
    def browse_output_file(self):
        """Open file dialog to select output video location."""
        filename = filedialog.asksaveasfilename(
            title="Save Short Video As",
            defaultextension=".mp4",
            filetypes=[
                ("MP4 files", "*.mp4"),
                ("All files", "*.*")
            ]
        )
        if filename:
            self.output_video_path.set(filename)
            
    def validate_inputs(self):
        """Validate user inputs before processing."""
        if not self.input_video_path.get():
            messagebox.showerror("Error", "Please select an input video file.")
            return False
            
        if not os.path.exists(self.input_video_path.get()):
            messagebox.showerror("Error", "Input video file does not exist.")
            return False
            
        if not self.output_video_path.get():
            messagebox.showerror("Error", "Please specify an output video name.")
            return False
            
        try:
            Config.validate()
        except ValueError as e:
            messagebox.showerror("Configuration Error", str(e))
            return False
            
        return True
        
    def update_config(self):
        """Update configuration with GUI values."""
        Config.FRAME_EXTRACTION_INTERVAL = self.analysis_interval.get()
        Config.INTERESTING_THRESHOLD = self.interesting_threshold.get()
        Config.MIN_SEGMENT_DURATION = self.min_segment_duration.get()
        Config.MAX_SEGMENT_DURATION = self.max_segment_duration.get()
        
    def preview_analysis(self):
        """Run analysis preview in background thread."""
        if not self.validate_inputs():
            return
            
        if self.is_processing:
            messagebox.showwarning("Warning", "Already processing. Please wait.")
            return
            
        self.update_config()
        self.start_processing()
        
        # Run in background thread
        thread = threading.Thread(target=self._preview_analysis_thread, daemon=True)
        thread.start()
        
    def create_short_video(self):
        """Create short video in background thread."""
        if not self.validate_inputs():
            return
            
        if self.is_processing:
            messagebox.showwarning("Warning", "Already processing. Please wait.")
            return
            
        self.update_config()
        self.start_processing()
        
        # Run in background thread
        thread = threading.Thread(target=self._create_video_thread, daemon=True)
        thread.start()
        
    def start_processing(self):
        """Start processing state."""
        self.is_processing = True
        self.preview_btn.config(state='disabled')
        self.create_btn.config(state='disabled')
        self.stop_btn.config(state='normal')
        self.progress_bar.start()
        self.results_text.delete(1.0, tk.END)
        
    def stop_processing(self):
        """Stop processing state."""
        self.is_processing = False
        self.preview_btn.config(state='normal')
        self.create_btn.config(state='normal')
        self.stop_btn.config(state='disabled')
        self.progress_bar.stop()
        self.status_label.config(text="Processing stopped")
        self.step_label.config(text="")
        
    def _preview_analysis_thread(self):
        """Background thread for preview analysis."""
        try:
            self.message_queue.put(("status", "Initializing video processor..."))
            processor = VideoProcessor(self.input_video_path.get())
            
            self.message_queue.put(("status", "Initializing AI analyzer..."))
            analyzer = VideoAnalyzer()
            
            self.message_queue.put(("status", f"Extracting frames from video..."))
            self.message_queue.put(("step", f"Video duration: {processor.duration:.1f}s"))
            frames = processor.extract_frames(interval_seconds=self.analysis_interval.get())
            
            self.message_queue.put(("status", f"Analyzing {len(frames)} frames with AI..."))
            analysis_results = analyzer.analyze_frames(frames)
            
            self.message_queue.put(("status", "Identifying interesting segments..."))
            segments = analyzer.identify_interesting_segments(analysis_results)
            
            # Store results
            self.analysis_results = analysis_results
            self.segments = segments
            
            # Display results
            self.message_queue.put(("results", self._format_preview_results(analysis_results, segments)))
            
            # Cleanup
            processor.cleanup_temp_files(frames)
            
            self.message_queue.put(("status", "Preview complete!"))
            self.message_queue.put(("step", ""))
            self.message_queue.put(("complete", "preview"))
            
        except Exception as e:
            self.message_queue.put(("error", f"Preview failed: {str(e)}"))
            
    def _create_video_thread(self):
        """Background thread for video creation."""
        try:
            self.message_queue.put(("status", "Initializing video processor..."))
            processor = VideoProcessor(self.input_video_path.get())
            
            self.message_queue.put(("status", "Initializing AI analyzer..."))
            analyzer = VideoAnalyzer()
            
            self.message_queue.put(("status", "Extracting frames from video..."))
            frames = processor.extract_frames(interval_seconds=self.analysis_interval.get())
            
            self.message_queue.put(("status", f"Analyzing {len(frames)} frames with AI..."))
            analysis_results = analyzer.analyze_frames(frames)
            
            self.message_queue.put(("status", "Identifying interesting segments..."))
            segments = analyzer.identify_interesting_segments(analysis_results)
            
            if not segments:
                self.message_queue.put(("error", "No interesting segments found! Try lowering the interest threshold."))
                return
                
            self.message_queue.put(("status", f"Creating {len(segments)} video segments..."))
            temp_dir = tempfile.mkdtemp(prefix='makeashort_')
            segments_dir = os.path.join(temp_dir, 'segments')
            segment_paths = processor.create_segments(segments, segments_dir)
            
            self.message_queue.put(("status", "Stitching segments into final video..."))
            processor.stitch_segments(segment_paths, self.output_video_path.get())
            
            # Cleanup
            self.message_queue.put(("status", "Cleaning up temporary files..."))
            processor.cleanup_temp_files(frames)
            
            if not self.keep_segments.get():
                for segment_path in segment_paths:
                    if os.path.exists(segment_path):
                        os.remove(segment_path)
                if os.path.exists(segments_dir) and not os.listdir(segments_dir):
                    os.rmdir(segments_dir)
            
            # Show results
            total_duration = sum(end - start for start, end in segments)
            result_text = f"✅ Success! Created short video: {self.output_video_path.get()}\n"
            result_text += f"📊 Final video duration: {total_duration:.1f}s from {len(segments)} segments\n\n"
            result_text += self._format_preview_results(analysis_results, segments)
            
            self.message_queue.put(("results", result_text))
            self.message_queue.put(("status", "Video creation complete!"))
            self.message_queue.put(("step", ""))
            self.message_queue.put(("complete", "create"))
            
        except Exception as e:
            self.message_queue.put(("error", f"Video creation failed: {str(e)}"))
            
    def _format_preview_results(self, analysis_results, segments):
        """Format analysis results for display."""
        if not segments:
            return "❌ No interesting segments found!\n💡 Try lowering the interest threshold in settings.\n"
            
        result_text = f"🎯 Found {len(segments)} interesting segments:\n\n"
        
        total_duration = 0
        for i, (start, end) in enumerate(segments):
            duration = end - start
            total_duration += duration
            result_text += f"  Segment {i+1}: {start:.1f}s - {end:.1f}s ({duration:.1f}s)\n"
        
        result_text += f"\nTotal duration: {total_duration:.1f}s\n\n"
        
        # Show top scoring frames
        result_text += "📊 Top scoring moments:\n"
        sorted_results = sorted(analysis_results, key=lambda x: x['interest_score'], reverse=True)
        for result in sorted_results[:10]:  # Top 10
            timestamp = result['timestamp']
            score = result['interest_score']
            description = result['description']
            status = "⭐" if score >= Config.INTERESTING_THRESHOLD else "  "
            result_text += f"{status} {timestamp:6.1f}s | Score: {score:.2f} | {description}\n"
            
        return result_text
        
    def check_queue(self):
        """Check message queue for updates from background threads."""
        try:
            while True:
                message_type, data = self.message_queue.get_nowait()
                
                if message_type == "status":
                    self.status_label.config(text=data)
                elif message_type == "step":
                    self.step_label.config(text=data)
                elif message_type == "results":
                    self.results_text.delete(1.0, tk.END)
                    self.results_text.insert(tk.END, data)
                elif message_type == "error":
                    self.stop_processing()
                    messagebox.showerror("Error", data)
                elif message_type == "complete":
                    self.stop_processing()
                    if data == "create":
                        messagebox.showinfo("Success", f"Short video created successfully!\n\nSaved as: {self.output_video_path.get()}")
                    
        except queue.Empty:
            pass
            
        # Schedule next check
        self.root.after(100, self.check_queue)


def main():
    """Run the GUI application."""
    root = tk.Tk()
    
    # Configure ttk style
    style = ttk.Style()
    
    # Try to use a modern theme if available
    available_themes = style.theme_names()
    if 'clam' in available_themes:
        style.theme_use('clam')
    elif 'alt' in available_themes:
        style.theme_use('alt')
    
    # Configure button style
    style.configure('Accent.TButton', font=('Arial', 10, 'bold'))
    
    app = VideoAnalysisGUI(root)
    
    # Center window on screen
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    root.mainloop()


if __name__ == '__main__':
    main()
