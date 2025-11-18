from flask import Blueprint, current_app, flash, redirect, render_template, url_for
from pathlib import Path
from .helpers import require_cloud_config

bp = Blueprint("dashboard", __name__, url_prefix="/dashboard")

STATUS_LABELS = {
    "waiting": "Waiting for annotation",
    "ready": "Ready to process",
    "processed": "Processed",
}

def init_app(app):
    app.register_blueprint(bp)

@bp.route("/")
def index():
    config = require_cloud_config()
    if not config:
        flash("Cloud connection is not configured.", "info")
        return redirect(url_for("auth.connect"))

    ready_to_process: list[dict] = []
    uploads_dir = Path(current_app.config["DEMO_UPLOADS_DIR"])

    try:
        objects = config.client.list_objects(config.bucket, prefix="", recursive=False)
        video_tasks = {}
        
        # Only show tasks task01-task08
        ALLOWED_TASKS = {f"task{i:02d}" for i in range(1, 9)}  # task01-task08
        
        for obj in objects:
            if obj.object_name.endswith("_video.mp4"):
                task_id = obj.object_name.replace("_video.mp4", "")
                # Filter: only show task01-task08
                if task_id in ALLOWED_TASKS:
                    video_tasks[task_id] = obj
        
        # Check which JSONs are uploaded for each task
        for task_id in sorted(video_tasks.keys()):
            task_dir = uploads_dir / task_id
            json_status = {}
            for i in range(1, 7):
                json_path = task_dir / f"annotation_{i}.json"
                json_status[f"has_json_{i}"] = json_path.exists()
            
            has_all_jsons = all(json_status.values())
            
            # Check if task was "processed" (check marker file)
            uploads_dir = Path(current_app.config["DEMO_UPLOADS_DIR"])
            task_uploads_dir = uploads_dir / task_id
            is_processed = (task_uploads_dir / ".processed").exists() if task_uploads_dir.exists() else False
            
            if is_processed:
                status = "processed"
            elif has_all_jsons:
                status = "ready"
            else:
                status = "waiting"
            
            task_data = {
                "id": task_id,
                "status": status,
                "status_label": STATUS_LABELS[status],
                **json_status,
                "has_all_jsons": has_all_jsons,
            }
            ready_to_process.append(task_data)
            
    except Exception as e:
        current_app.logger.error(f"Error loading tasks: {e}")
        flash(f"Error loading tasks: {e}", "error")

    return render_template("dashboard.html", ready_to_process=ready_to_process)

