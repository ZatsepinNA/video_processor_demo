from dataclasses import dataclass
from minio import Minio

def build_minio_client(endpoint: str, access_key: str, secret_key: str, *, secure: bool = False) -> Minio:
    return Minio(
        endpoint,
        access_key=access_key,
        secret_key=secret_key,
        secure=secure,
    )

@dataclass
class CloudConfig:
    client: Minio
    bucket: str





