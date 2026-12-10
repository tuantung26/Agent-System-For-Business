import logging
import sys


def configure_server_logging():
    logging.basicConfig(level=logging.WARNING, stream=sys.stderr)
