from .Filters import LogDebugFilter
import logging

def superlog(msg, lvl):
    logging.log(lvl, msg)

def info(msg):
    superlog(msg, logging.INFO)

def debug(msg):
    superlog(msg, logging.DEBUG)

def error(msg):
    superlog(msg, logging.ERROR)

def warning(msg):
    superlog(msg, logging.WARNING)

logging.addLevelName(35, 'SUCCESS')

def success(msg):
    superlog(msg, 35)