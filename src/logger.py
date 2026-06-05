import logging
import os

LOG_FILE = "logs.log"

logging.basicConfig(
    filename=LOG_FILE,
    format='[ %(asctime)s ] %(lineno)d %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)