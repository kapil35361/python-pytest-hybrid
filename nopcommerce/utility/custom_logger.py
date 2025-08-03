import logging


class log_maker:

    @staticmethod
    def log_gen():
        logging.basicConfig(filename='.\\logs\\nopcommerce.log',format='%(asctime)s %(levelname)s %(message)s',datefmt='%y-%d-%b-%y %H:%M:%S',force=True)

        logger = logging.getLogger()
        logger.setLevel(logging.INFO)
        return logger