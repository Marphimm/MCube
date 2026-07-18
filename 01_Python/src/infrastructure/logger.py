import logging
import os


class Logger:

    def __init__(self):

        os.makedirs("logs", exist_ok=True)

        logging.basicConfig(

            level=logging.INFO,

            format="%(asctime)s | %(levelname)s | %(message)s",

            handlers=[

                logging.FileHandler("logs/mcube.log"),

                logging.StreamHandler()

            ]

        )

        self.logger = logging.getLogger("MCube")

    def info(self, message):

        self.logger.info(message)

    def warning(self, message):

        self.logger.warning(message)

    def error(self, message):

        self.logger.error(message)