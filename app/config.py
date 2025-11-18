import os


PROCESSED_RESULTS_DIR = os.path.abspath(os.environ.get("PROCESSED_RESULTS", "processed_results"))
DEMO_UPLOADS_DIR = os.path.abspath(os.environ.get("DEMO_UPLOADS_DIR", "demo_uploads"))

# Pre-configured dataset names for demo (will be updated with actual names)
# Format: "username/dataset-name"
DEMO_DATASET_1 = os.environ.get("DEMO_DATASET_1", "username/dataset-name-1")
DEMO_DATASET_2 = os.environ.get("DEMO_DATASET_2", "username/dataset-name-2")


def configure_app(app):
    os.makedirs(PROCESSED_RESULTS_DIR, exist_ok=True)
    os.makedirs(DEMO_UPLOADS_DIR, exist_ok=True)

    app.config.update(
        PROCESSED_RESULTS=PROCESSED_RESULTS_DIR,
        DEMO_UPLOADS_DIR=DEMO_UPLOADS_DIR,
        DEMO_DATASET_1=DEMO_DATASET_1,
        DEMO_DATASET_2=DEMO_DATASET_2,
    )


