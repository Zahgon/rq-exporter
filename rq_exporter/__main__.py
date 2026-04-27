"""
Main Entrypoint.
Usage:
    $ # Start the HTTP server
    $ python -m rq_exporter
    $ # Start the HTTP server on a specific port and host
    $ python -m rq_exporter --host localhost --port 8080
    $ # Set Redis host and password
    $ python -m rq_exporter --redis-host 192.168.1.10 --redis-pass 123456
    $ # Set Redis URL
    $ python -m rq_exporter --redis-url redis://:123456@redis_host:6379/0
"""
import sys
import signal
import time
import logging
import argparse
from prometheus_client import start_wsgi_server
from prometheus_client.core import REGISTRY
from redis.exceptions import RedisError
from rq.utils import import_attribute
from .collector import RQCollector
from .utils import get_redis_connection
from . import config
from .__version__ import __version__
logger = logging.getLogger(__package__)
def parse_args():
    """Parse the command line arguments."""
    pass
def main():
    """Register the RQ collector and start a WSGI server."""
    pass
if __name__ == '__main__':
    def signal_handler(sig, frame):
        pass
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    main()
