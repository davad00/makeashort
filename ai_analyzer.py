"""AI-powered video content analysis using Google Gemini."""
import google.generativeai as genai
from typing import List, Tuple, Dict
import json
import re
from config import Config


class VideoAnalyzer:
    def __init__(self):
        Config.validate()
        genai.configure(api_key=Config.GEMINI_API_KEY)
        self.model = genai.GenerativeModel(Config.GEMINI_MODEL)
    
    def analyze_frames(self, frame_data: List[Tuple[float, str]]) -> List[Dict]:
        """
        Analyze video frames to identify interesting content.
        
        Args:
            frame_data: List of (timestamp, frame_path) tuples
            
        Returns:
            List of analysis results with timestamps and interest scores
        """
        results = []
        
        # Process frames in batches to respect API limits
        batch_size = Config.MAX_FRAMES_PER_REQUEST
        for i in range(0, len(frame_data), batch_size):
            batch = frame_data[i:i + batch_size]
            batch_results = self._analyze_frame_batch(batch)
            results.extend(batch_results)
        
        return results
    
    def _analyze_frame_batch(self, frame_batch: List[Tuple[float, str]]) -> List[Dict]:
        """Analyze a batch of frames."""
        results = []
        
        for timestamp, frame_path in frame_batch:
            try:
                # Upload image to Gemini
                image_file = genai.upload_file(frame_path)
                
                # Create analysis prompt
                prompt = self._create_analysis_prompt()
                
                # Get AI response
                response = self.model.generate_content([prompt, image_file])
                
                # Parse response
                analysis = self._parse_response(response.text, timestamp)
                results.append(analysis)
                
                # Clean up uploaded file
                genai.delete_file(image_file.name)
                
            except Exception as e:
                print(f"Error analyzing frame at {timestamp}s: {e}")
                results.append({
                    'timestamp': timestamp,
                    'interest_score': 0.0,
                    'description': 'Analysis failed',
                    'tags': []
                })
        
        return results
    
    def _create_analysis_prompt(self) -> str:
        """Create the prompt for video frame analysis."""
        return """
        Analyze this video frame and determine how "interesting" or engaging it is for creating short-form content (like TikTok, YouTube Shorts, Instagram Reels).

        Consider these factors:
        - Visual appeal and composition
        - Action or movement
        - Emotional content or expressions
        - Unique or surprising elements
        - Text or graphics that add value
        - Overall entertainment or educational value

        Respond with a JSON object containing:
        {
            "interest_score": <float between 0.0 and 1.0>,
            "description": "<brief description of what makes this interesting or not>",
            "tags": ["<relevant tags like 'action', 'text', 'face', 'dramatic', etc.>"]
        }

        Be strict with scoring - only give high scores (>0.7) to truly engaging content.
        """
    
    def _parse_response(self, response_text: str, timestamp: float) -> Dict:
        """Parse the AI response into structured data."""
        try:
            # Extract JSON from response
            json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
            if json_match:
                json_data = json.loads(json_match.group())
                return {
                    'timestamp': timestamp,
                    'interest_score': float(json_data.get('interest_score', 0.0)),
                    'description': json_data.get('description', ''),
                    'tags': json_data.get('tags', [])
                }
        except (json.JSONDecodeError, ValueError) as e:
            print(f"Error parsing AI response: {e}")
        
        # Fallback for parsing errors
        return {
            'timestamp': timestamp,
            'interest_score': 0.0,
            'description': 'Failed to parse analysis',
            'tags': []
        }
    
    def identify_interesting_segments(self, analysis_results: List[Dict]) -> List[Tuple[float, float]]:
        """
        Identify continuous segments of interesting content.
        
        Args:
            analysis_results: List of frame analysis results
            
        Returns:
            List of (start_time, end_time) tuples for interesting segments
        """
        # Sort by timestamp
        sorted_results = sorted(analysis_results, key=lambda x: x['timestamp'])
        
        segments = []
        current_segment_start = None
        
        for result in sorted_results:
            timestamp = result['timestamp']
            interest_score = result['interest_score']
            
            if interest_score >= Config.INTERESTING_THRESHOLD:
                if current_segment_start is None:
                    current_segment_start = timestamp
            else:
                if current_segment_start is not None:
                    # End current segment
                    segment_end = timestamp
                    segment_duration = segment_end - current_segment_start
                    
                    # Check if segment meets duration requirements
                    if (Config.MIN_SEGMENT_DURATION <= segment_duration <= Config.MAX_SEGMENT_DURATION):
                        segments.append((current_segment_start, segment_end))
                    elif segment_duration > Config.MAX_SEGMENT_DURATION:
                        # Split long segments
                        segments.extend(self._split_long_segment(
                            current_segment_start, segment_end, Config.MAX_SEGMENT_DURATION
                        ))
                    
                    current_segment_start = None
        
        # Handle case where video ends during an interesting segment
        if current_segment_start is not None:
            segment_end = sorted_results[-1]['timestamp'] + 2  # Add small buffer
            segment_duration = segment_end - current_segment_start
            
            if segment_duration >= Config.MIN_SEGMENT_DURATION:
                if segment_duration <= Config.MAX_SEGMENT_DURATION:
                    segments.append((current_segment_start, segment_end))
                else:
                    segments.extend(self._split_long_segment(
                        current_segment_start, segment_end, Config.MAX_SEGMENT_DURATION
                    ))
        
        return segments
    
    def _split_long_segment(self, start_time: float, end_time: float, max_duration: float) -> List[Tuple[float, float]]:
        """Split a long segment into smaller chunks."""
        segments = []
        current_start = start_time
        
        while current_start < end_time:
            current_end = min(current_start + max_duration, end_time)
            segments.append((current_start, current_end))
            current_start = current_end
        
        return segments
