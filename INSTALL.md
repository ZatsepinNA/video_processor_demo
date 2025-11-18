# Video Processor Demo - Installation Guide

## Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Add logo (optional):**
   - Place Moscow City University logo as `app/static/logo.png`
   - If logo is missing, the app will work but logo won't display

3. **Run the application:**
   ```bash
   python run.py
   ```

4. **Access the demo:**
   - Open browser: http://localhost:5002
   - Connect to cloud storage (MinIO/S3)
   - Upload videos (Step 1-2 work as normal)
   - On Step 3: Upload 6 JSON files per task
   - Click "Process" button (shows fake progress bar)
   - Click "Publish" to enter HF credentials

## Demo Features

- **6 JSON Uploads**: Each task requires 6 JSON files (instead of 2)
- **Fake Processing**: Progress bar simulation (no actual processing)
- **Simplified Publish**: Just enter HF token and dataset names
- **White-Red Design**: University branding

## File Structure

```
video_processor_demo/
├── app/
│   ├── routes/          # Flask routes
│   ├── templates/       # HTML templates
│   ├── static/          # CSS and logo
│   └── services/        # Cloud services
├── demo_uploads/        # JSON files saved here
└── run.py               # Main entry point
```

## Notes

- JSON files are saved locally in `demo_uploads/<task_id>/`
- Processing is completely fake (just shows progress)
- Publishing doesn't actually upload (just validates token)
- Original project remains untouched in `video_processor_v2/`





