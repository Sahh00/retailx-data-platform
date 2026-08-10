import psycopg2
from sqlalchemy import create_engine, Engine
from common.config import pg_config
from common.exceptions import DatabaseConnectionError
from common.logger import get_logger

logger = get_logger("common.postgres")

class PostgresConnector:
    def __init__(self):
        self.config = pg_config

    def get_engine(self) -> Engine:
        try:
            return create_engine(pg_config.connection_url)
        except Exception as e:
            logger.error(f"Erro ao criar SQLAlchemy Engine: {e}")
            raise DatabaseConnectionError(e)

    def get_raw_connection(self):
        try:
            return psycopg2.connect(
                host=self.config.host,
                port=self.config.port,
                dbname=self.config.database,
                user=self.config.user,
                password=self.config.password
            )
        except Exception as e:
            logger.error(f"Erro de conexão com PostgreSQL: {e}")
            raise DatabaseConnectionError(e)