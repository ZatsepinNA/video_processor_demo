from flask import session
from ..services.cloud import CloudConfig, build_minio_client

def require_cloud_config():
    """Get cloud config from session or return None."""
    creds = session.get("cloud_credentials")
    if not creds:
        return None
    
    try:
        client = build_minio_client(
            creds["endpoint"],
            creds["access_key"],
            creds["secret_key"],
            secure=False,
        )
        return CloudConfig(client=client, bucket=creds["bucket"])
    except Exception:
        return None





