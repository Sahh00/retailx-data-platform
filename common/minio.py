from minio import Minio
from minio.error import S3Error
from common.config import minio_config
from common.exceptions import MinioStorageError
from common.logger import get_logger

logger = get_logger("common.minio")

class MinioClient:
    def __init__(self):
        try:
            self.client = Minio(
                endpoint=minio_config.endpoint,
                access_key=minio_config.access_key,
                secret_key=minio_config.secret_key,
                secure=minio_config.secure
            )
        except Exception as e:
            logger.error(f"Erro ao inicializar MinIO client: {e}")
            raise MinioStorageError(e)

    def create_bucket_if_not_exists(self, bucket_name: str):
        try:
            if not self.client.bucket_exists(bucket_name):
                self.client.make_bucket(bucket_name)
                logger.info(f"Bucket '{bucket_name}' criado com sucesso.")
        except S3Error as e:
            logger.error(f"Erro ao criar/verificar bucket '{bucket_name}': {e}")
            raise MinioStorageError(e)