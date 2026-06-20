from src.utils.logger import logger
import pandas as pd


def read_source_file(filename):
    try:
        if filename.lower().endswith('.csv'):
            logger.info("Reading file: %s", filename)
            df = pd.read_csv(filename)
            logger.info("Rows loaded: %d", len(df))
        return df
    except Exception as e:
        logger.exception("Error while reading file %s", filename)
        raise
    
