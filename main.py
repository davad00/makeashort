#!/usr/bin/env python3
"""
Automated Video Analysis and Short Creation Tool

This tool analyzes videos using AI to identify interesting segments
and automatically creates short-form content by stitching those segments together.
"""
import click
import os
import tempfile
from tqdm import tqdm
from video_processor import VideoProcessor
from ai_analyzer import VideoAnalyzer
from config import Config


@click.command()
@click.argument('input_video', type=click.Path(exists=True))
@click.option('--output', '-o', default='output_short.mp4', help='Output video file name')
@click.option('--temp-dir', default=None, help='Temporary directory for processing')
@click.option('--keep-segments', is_flag=True, help='Keep individual segments after processing')
@click.option('--analysis-interval', default=2.0, help='Interval between frame analysis (seconds)')
def main(input_video, output, temp_dir, keep_segments, analysis_interval):
    """
    Analyze a video and create a short compilation of interesting segments.
    
    INPUT_VIDEO: Path to the input video file
    """
    try:
        # Validate configuration
        Config.validate()
        
        # Set up temporary directory
        if temp_dir is None:
            temp_dir = tempfile.mkdtemp(prefix='makeashort_')
        elif not os.path.exists(temp_dir):
            os.makedirs(temp_dir)
        
        segments_dir = os.path.join(temp_dir, 'segments')
        
        click.echo(f"🎬 Processing video: {input_video}")
        click.echo(f"📁 Working directory: {temp_dir}")
        
        # Initialize components
        processor = VideoProcessor(input_video)
        analyzer = VideoAnalyzer()
        
        # Step 1: Extract frames
        click.echo("\n🖼️  Extracting frames for analysis...")
        frames = processor.extract_frames(interval_seconds=analysis_interval)
        click.echo(f"Extracted {len(frames)} frames")
        
        # Step 2: Analyze frames with AI
        click.echo("\n🤖 Analyzing frames with AI...")
        with tqdm(total=len(frames), desc="Analyzing") as pbar:
            analysis_results = []
            
            # Process in smaller batches for better progress tracking
            batch_size = 5
            for i in range(0, len(frames), batch_size):
                batch = frames[i:i + batch_size]
                batch_results = analyzer.analyze_frames(batch)
                analysis_results.extend(batch_results)
                pbar.update(len(batch))
        
        # Step 3: Identify interesting segments
        click.echo("\n⭐ Identifying interesting segments...")
        segments = analyzer.identify_interesting_segments(analysis_results)
        
        if not segments:
            click.echo("❌ No interesting segments found!")
            click.echo("💡 Try adjusting the INTERESTING_THRESHOLD in config.py")
            return
        
        click.echo(f"Found {len(segments)} interesting segments:")
        total_duration = 0
        for i, (start, end) in enumerate(segments):
            duration = end - start
            total_duration += duration
            click.echo(f"  Segment {i+1}: {start:.1f}s - {end:.1f}s ({duration:.1f}s)")
        
        click.echo(f"Total interesting content: {total_duration:.1f}s")
        
        # Step 4: Create video segments
        click.echo("\n✂️  Creating video segments...")
        with tqdm(total=len(segments), desc="Creating segments") as pbar:
            segment_paths = processor.create_segments(segments, segments_dir)
            pbar.update(len(segments))
        
        # Step 5: Stitch segments together
        click.echo("\n🔗 Stitching segments into final video...")
        processor.stitch_segments(segment_paths, output)
        
        # Cleanup
        click.echo("\n🧹 Cleaning up...")
        processor.cleanup_temp_files(frames)
        
        if not keep_segments:
            for segment_path in segment_paths:
                if os.path.exists(segment_path):
                    os.remove(segment_path)
            if os.path.exists(segments_dir) and not os.listdir(segments_dir):
                os.rmdir(segments_dir)
        
        click.echo(f"\n✅ Success! Created short video: {output}")
        click.echo(f"📊 Final video duration: {total_duration:.1f}s from {len(segments)} segments")
        
        if keep_segments:
            click.echo(f"🎬 Individual segments saved in: {segments_dir}")
        
    except Exception as e:
        click.echo(f"\n❌ Error: {e}")
        return 1


@click.command()
@click.argument('input_video', type=click.Path(exists=True))
@click.option('--interval', default=5.0, help='Analysis interval in seconds')
def preview(input_video, interval):
    """
    Preview the analysis results without creating a video.
    
    INPUT_VIDEO: Path to the input video file
    """
    try:
        Config.validate()
        
        processor = VideoProcessor(input_video)
        analyzer = VideoAnalyzer()
        
        click.echo(f"🎬 Analyzing video: {input_video}")
        click.echo(f"📏 Duration: {processor.duration:.1f}s")
        
        # Extract and analyze frames
        frames = processor.extract_frames(interval_seconds=interval)
        click.echo(f"🖼️  Analyzing {len(frames)} frames...")
        
        analysis_results = analyzer.analyze_frames(frames)
        
        # Show results
        click.echo("\n📊 Analysis Results:")
        for result in sorted(analysis_results, key=lambda x: x['interest_score'], reverse=True):
            timestamp = result['timestamp']
            score = result['interest_score']
            description = result['description']
            tags = ', '.join(result['tags'])
            
            status = "⭐" if score >= Config.INTERESTING_THRESHOLD else "  "
            click.echo(f"{status} {timestamp:6.1f}s | Score: {score:.2f} | {description}")
            if tags:
                click.echo(f"        Tags: {tags}")
        
        # Show segments
        segments = analyzer.identify_interesting_segments(analysis_results)
        if segments:
            click.echo(f"\n🎯 Would create {len(segments)} segments:")
            for i, (start, end) in enumerate(segments):
                duration = end - start
                click.echo(f"  Segment {i+1}: {start:.1f}s - {end:.1f}s ({duration:.1f}s)")
        else:
            click.echo("\n❌ No segments would be created with current settings")
        
        # Cleanup
        processor.cleanup_temp_files(frames)
        
    except Exception as e:
        click.echo(f"\n❌ Error: {e}")
        return 1


# Create CLI with multiple commands
@click.group()
def cli():
    """Automated Video Analysis and Short Creation Tool"""
    pass

cli.add_command(main, name='create')
cli.add_command(preview, name='preview')


if __name__ == '__main__':
    cli()
