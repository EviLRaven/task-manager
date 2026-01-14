import logging

def setup_logger(name=__name__):
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    if not logger.handlers:
        handler = logging.StreamHandler()
        handler.setLevel(logging.INFO)
        formatter = logging.Formatter('[ %(asctime)s %(levelname)s \n%(message)s ]')
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    return logger