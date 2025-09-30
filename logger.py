import logging

def setup_logger():
    logging.basicConfig(
        level=logging.ERROR,
        format='%(asctime)s - %(levelname)s - %(message)s',
        filename='error.log',
        filemode='a'
    )
    return logging.getLogger()