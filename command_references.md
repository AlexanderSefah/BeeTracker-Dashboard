

# Running it on my PC
uv run external_tracker.py --rtsp rtsp://127.0.0.1:8554/demo

# Or with demo.py (view it in browser)
uv run demo.py --rtsp rtsp://127.0.0.1:8554/demo
# Not publishing, and directly from .mp4 (browser stream)
uv run demo.py --video "C:\path\to\purple_bee_video.mp4" --no-publish


# Starting up

# TERMINAL 1: Start MediaMTX
cd C:\bee-demo
.\mediamtx.exe

# TERMINAL 2: Loop the MP4 forever and publish it as RTSP
cd C:\bee-demo
ffmpeg -re -stream_loop -1 -i ".\bees.mp4" -c copy -f rtsp rtsp://127.0.0.1:8554/demo

# Stream is: rtsp://127.0.0.1:8554/demo
- Optional test is running `ffplay rtsp://127.0.0.1:8554/demo` in powershell
- Or for HLS: http://localhost:8888/processed/


# To record sample footage (saves to current directory)
ffmpeg -rtsp_transport tcp -i rtsp://127.0.0.1:8554/processed -t 15 -c copy tracking_sample.mp4

# Detection only, no tracking (YOLO)
uv run yolo predict model=bee.pt source="rtsp://127.0.0.1:8554/demo" imgsz=1024 conf=0.5 iou=0.5 show=True
# Tracking test (YOLO)


# Using live_tracker.py:
uv run live_tracker.py --video "C:\Users\Recor\beeTracker\bee-demo\bees.mp4"