from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from ..services.cloud import CloudConfig, build_minio_client

bp = Blueprint("auth", __name__, url_prefix="/auth")

def init_app(app):
    app.register_blueprint(bp)

@bp.route("/connect", methods=["GET", "POST"])
def connect():
    if request.method == "POST":
        endpoint = request.form.get("endpoint", "").strip()
        access_key = request.form.get("access_key", "").strip()
        secret_key = request.form.get("secret_key", "").strip()
        bucket = request.form.get("bucket", "").strip()
        
        if not all([endpoint, access_key, secret_key, bucket]):
            flash("All fields are required.", "error")
            return render_template("connect.html")
        
        try:
            client = build_minio_client(endpoint, access_key, secret_key, secure=False)
            if not client.bucket_exists(bucket):
                client.make_bucket(bucket)
            
            session["cloud_credentials"] = {
                "endpoint": endpoint,
                "access_key": access_key,
                "secret_key": secret_key,
                "bucket": bucket,
            }
            flash("Connected successfully!", "success")
            return redirect(url_for("dashboard.index"))
        except Exception as e:
            flash(f"Connection failed: {e}", "error")
    
    return render_template("connect.html")

@bp.route("/disconnect")
def disconnect():
    session.pop("cloud_credentials", None)
    flash("Disconnected.", "info")
    return redirect(url_for("index.home"))





