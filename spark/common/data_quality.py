from pyspark.sql import DataFrame
from common.exceptions import DataQualityValidationError
from common.logger import get_logger

logger = get_logger("spark.data_quality")

class DataQualityChecker:

    @staticmethod
    def validate_not_empty(df: DataFrame, step_name: str):
        count = df.count()
        if count == 0:
            raise DataQualityValidationError(f"Erro de Validação [{step_name}]: O DataFrame está vazio!")
        logger.info(f"Validação OK [{step_name}]: {count} registros encontrados.")

    @staticmethod
    def validate_no_nulls(df: DataFrame, columns: list, step_name: str):
        for col in columns:
            null_count = df.filter(df[col].isNull()).count()
            if null_count > 0:
                raise DataQualityValidationError(
                    f"Erro de Validação [{step_name}]: Coluna '{col}' contém {null_count} valores nulos."
                )
        logger.info(f"Validação de Nulos OK [{step_name}] para as colunas: {columns}")