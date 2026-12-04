"""
Test static-ffmpeg integration
"""
import sys
import os
import subprocess

try:
    import static_ffmpeg
    print("1. static-ffmpeg imported successfully")
    
    # Add paths
    static_ffmpeg.add_paths()
    print("2. Ffmpeg paths added")
    
    # Test running ffmpeg
    print("3. Testing ffmpeg command...")
    result = subprocess.run(['ffmpeg', '-version'], capture_output=True, text=True)
    
    if result.returncode == 0:
        print("   ✓ ffmpeg is available!")
        print(f"   ✓ Version info: {result.stdout.splitlines()[0]}")
    else:
        print("   ✗ ffmpeg returned error code")
        print(result.stderr)
        
except Exception as e:
    print(f"   ✗ Error: {e}")
    import traceback
    traceback.print_exc()

print("-" * 30)
print("PATH check:")
path_dirs = os.environ['PATH'].split(os.pathsep)
ffmpeg_in_path = any('ffmpeg' in p.lower() for p in path_dirs)
print(f"ffmpeg-like directory in PATH: {ffmpeg_in_path}")
