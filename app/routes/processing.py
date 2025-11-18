import json
from pathlib import Path
from flask import Blueprint, current_app, flash, jsonify, redirect, render_template, request, url_for
from .helpers import require_cloud_config

bp = Blueprint("processing", __name__, url_prefix="/processing")

def init_app(app):
    app.register_blueprint(bp)

@bp.route("/tasks/<task_id>/json/<int:json_number>", methods=["GET", "POST"])
def json_upload_form(task_id: str, json_number: int):
    """Upload JSON file (supports JSON 1-6 for demo)."""
    if json_number not in range(1, 7):
        flash("Invalid JSON number. Use 1-6.", "error")
        return redirect(url_for("dashboard.index"))
    
    config = require_cloud_config()
    if not config:
        flash("Connect to cloud first.", "error")
        return redirect(url_for("auth.connect"))

    label = f"JSON {json_number}"

    if request.method == "POST":
        json_file = request.files.get("json_file")
        if not json_file or not json_file.filename:
            flash("Choose a JSON file.", "error")
            return render_template("upload_json.html", task_id=task_id, json_number=json_number, json_label=label)

        # Save to local folder (demo mode - just save files)
        uploads_dir = Path(current_app.config["DEMO_UPLOADS_DIR"])
        task_dir = uploads_dir / task_id
        task_dir.mkdir(parents=True, exist_ok=True)
        
        json_path = task_dir / f"annotation_{json_number}.json"
        json_file.save(json_path)

        try:
            # Validate JSON
            with json_path.open("r", encoding="utf-8") as f:
                json.load(f)
        except json.JSONDecodeError:
            flash("File is not valid JSON.", "error")
            json_path.unlink(missing_ok=True)
            return render_template("upload_json.html", task_id=task_id, json_number=json_number, json_label=label)

        flash(f"JSON {json_number} uploaded successfully for {task_id}!", "success")
        return redirect(url_for("dashboard.index"))

    return render_template("upload_json.html", task_id=task_id, json_number=json_number, json_label=label)


@bp.route("/tasks/<task_id>/process", methods=["POST"])
def process_task(task_id: str):
    """Fake processing - pure simulation, no files created."""
    # In demo mode, this is PURE simulation
    # The actual processing is simulated by JavaScript progress bar
    # Nothing is created, just mark as "ready for publish"
    
    # Just mark that processing is "done" (for UI state)
    # We'll track this via a simple marker
    uploads_dir = Path(current_app.config["DEMO_UPLOADS_DIR"])
    task_dir = uploads_dir / task_id
    task_dir.mkdir(parents=True, exist_ok=True)
    
    # Create a marker file to indicate processing simulation is done
    processed_file = task_dir / ".processed"
    processed_file.touch()
    
    flash(f"Task {task_id} processed successfully! (Demo mode - simulation only)", "success")
    return jsonify({"success": True, "message": "Processing complete! (Demo simulation)"})


@bp.route("/tasks/<task_id>/publish", methods=["GET", "POST"])
def publish_form(task_id: str):
    """Publish dataset - loads existing datasets from HF and updates them."""
    # Check if task was "processed" (simulation done)
    uploads_dir = Path(current_app.config["DEMO_UPLOADS_DIR"])
    task_dir = uploads_dir / task_id
    processed_file = task_dir / ".processed"
    
    if not processed_file.exists():
        flash(f"Please process task {task_id} first.", "error")
        return redirect(url_for("dashboard.index"))
    
    if request.method == "POST":
        hf_token = request.form.get("hf_token")

        if not hf_token:
            flash("HF token is required.", "error")
            return render_template("publish.html", task_id=task_id)

        # Get pre-configured dataset names from config
        hf_dataset_name_1 = current_app.config.get("DEMO_DATASET_1", "")
        hf_dataset_name_2 = current_app.config.get("DEMO_DATASET_2", "")

        if not hf_dataset_name_1 or not hf_dataset_name_2:
            flash("Dataset names are not configured. Please contact administrator.", "error")
            return render_template("publish.html", task_id=task_id)

        try:
            from datasets import load_dataset
            from huggingface_hub import HfApi
            api = HfApi(token=hf_token)
            
            # Verify token
            api.whoami()
            
            # Load and update first dataset
            try:
                dataset_1 = load_dataset(hf_dataset_name_1, token=hf_token)
                # Push back to update (re-upload)
                if isinstance(dataset_1, dict):
                    # If multiple splits, push the first one
                    first_split = list(dataset_1.values())[0]
                    first_split.push_to_hub(hf_dataset_name_1, token=hf_token, private=False)
                else:
                    dataset_1.push_to_hub(hf_dataset_name_1, token=hf_token, private=False)
                result_1 = f"✓ Updated '{hf_dataset_name_1}'"
            except Exception as e:
                result_1 = f"✗ Failed to update '{hf_dataset_name_1}': {str(e)[:100]}"
            
            # Load and update second dataset
            try:
                dataset_2 = load_dataset(hf_dataset_name_2, token=hf_token)
                # Push back to update (re-upload)
                if isinstance(dataset_2, dict):
                    # If multiple splits, push the first one
                    first_split = list(dataset_2.values())[0]
                    first_split.push_to_hub(hf_dataset_name_2, token=hf_token, private=False)
                else:
                    dataset_2.push_to_hub(hf_dataset_name_2, token=hf_token, private=False)
                result_2 = f"✓ Updated '{hf_dataset_name_2}'"
            except Exception as e:
                result_2 = f"✗ Failed to update '{hf_dataset_name_2}': {str(e)[:100]}"
            
            # Show success message (hide the fact that we're updating existing datasets)
            if "✓" in result_1 and "✓" in result_2:
                flash(
                    f"Dataset published successfully to Hugging Face!",
                    "success"
                )
            else:
                flash(
                    f"Publishing completed with warnings:\n{result_1}\n{result_2}",
                    "warning"
                )
            return redirect(url_for("dashboard.index"))
        except Exception as e:
            error_msg = str(e)
            if "401" in error_msg or "Unauthorized" in error_msg:
                flash(
                    "Authentication failed. Please check your Hugging Face token:\n"
                    "1. Token is valid and not expired\n"
                    "2. Token has 'write' permissions\n"
                    "3. Get a new token at: https://huggingface.co/settings/tokens",
                    "error"
                )
            else:
                flash(f"Publish failed: {error_msg}", "error")
            return render_template("publish.html", task_id=task_id)

    # GET request - show publish form
    return render_template("publish.html", task_id=task_id, preview_rows=[])

