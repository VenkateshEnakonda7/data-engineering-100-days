import logging

logger = logging.getLogger("pipeline")
logger.setLevel(logging.INFO)   

handler = logging.FileHandler("logs/pipeline.log")

formatter = logging.Formatter(
    "%(asctime)s - %(levelname)s - %(name)s - %(message)s"
    )

handler.setFormatter(formatter)
logger.addHandler(handler)