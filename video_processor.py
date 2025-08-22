"""Video processing utilities for extracting frames and creating clips."""
import cv2
import os
from typing import List, Tuple
from moviepy.editor import VideoFileClip
import tempfile


class VideoProcessor:
    def __init__(self, video_path: str):
        self.video_path = video_path
        self.video = None
        self.fps = None
        self.duration = None
        self._load_video_info()
    
    def _load_video_info(self):
        """Load basic video information."""
        cap = cv2.VideoCapture(self.video_path)
        if not cap.isOpened():
            raise ValueError(f"Could not open video file: {self.video_path}")
        
        self.fps = cap.get(cv2.CAP_PROP_FPS)
        frame_count = cap.get(cv2.CAP_PROP_FRAME_COUNT)
        self.duration = frame_count / self.fps
        cap.release()
    
    def extract_frames(self, interval_seconds: float = 2.0) -> List[Tuple[float, str]]:
        """
        Extract frames from video at specified intervals.
        
        Args:
            interval_seconds: Interval between extracted frames
            
        Returns:
            List of tuples (timestamp, frame_path)
        """
        cap = cv2.VideoCapture(self.video_path)
        frames = []
        
        # Create temporary directory for frames
        temp_dir = tempfile.mkdtemp(prefix='video_frames_')
        
        frame_number = 0
        interval_frames = int(self.fps * interval_seconds)
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            
            if frame_number % interval_frames == 0:
                timestamp = frame_number / self.fps
                frame_path = os.path.join(temp_dir, f'frame_{timestamp:.2f}.jpg')
                cv2.imwrite(frame_path, frame)
                frames.append((timestamp, frame_path))
            
            frame_number += 1
        
        cap.release()
        return frames
    
    def create_segments(self, timestamps: List[Tuple[float, float]], output_dir: str) -> List[str]:
        """
        Create video segments from timestamp pairs.
        
        Args:
            timestamps: List of (start_time, end_time) tuples
            output_dir: Directory to save segments
            
        Returns:
            List of paths to created segment files
        """
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        video_clip = VideoFileClip(self.video_path)
        segment_paths = []
        
        for i, (start_time, end_time) in enumerate(timestamps):
            segment = video_clip.subclip(start_time, end_time)
            segment_path = os.path.join(output_dir, f'segment_{i:03d}_{start_time:.1f}-{end_time:.1f}.mp4')
            segment.write_videofile(segment_path, verbose=False, logger=None)
            segment_paths.append(segment_path)
            segment.close()
        
        video_clip.close()
        return segment_paths
    
    def stitch_segments(self, segment_paths: List[str], output_path: str):
        """
        Stitch multiple video segments into a single video.
        
        Args:
            segment_paths: List of paths to video segments
            output_path: Path for the final stitched video
        """
        if not segment_paths:
            raise ValueError("No segments to stitch")
        
        clips = [VideoFileClip(path) for path in segment_paths]
        final_video = clips[0]
        
        for clip in clips[1:]:
            final_video = final_video.concatenate_videoclip(clip)
        
        final_video.write_videofile(output_path, verbose=False, logger=None)
        
        # Clean up
        for clip in clips:
            clip.close()
        final_video.close()
    
    def cleanup_temp_files(self, frame_paths: List[Tuple[float, str]]):
        """Clean up temporary frame files."""
        temp_dirs = set()
        for _, frame_path in frame_paths:
            if os.path.exists(frame_path):
                os.remove(frame_path)
                temp_dirs.add(os.path.dirname(frame_path))
        
        # Remove empty temp directories
        for temp_dir in temp_dirs:
            if os.path.exists(temp_dir) and not os.listdir(temp_dir):
                os.rmdir(temp_dir)
