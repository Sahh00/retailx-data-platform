class DataPlatformException(Exception):
    """Exceção base para a plataforma de dados RetailX."""
    pass

class DatabaseConnectionError(DataPlatformException):
    """Lançada quando falha a conexão com o banco de dados (PostgreSQL/Trino)."""
    pass

class MinioStorageError(DataPlatformException):
    """Lançada em falhas de upload, download ou verificação no S3/MinIO."""
    pass

class DataQualityValidationError(DataPlatformException):
    """Lançada quando regras de validação de qualidade dos dados falham."""
    pass