from . import LogDebugFilter

DEBUG = True
#DEBUG = False

dict_config = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'default': {
            'format': '[%(asctime)s] %(levelname)s in %(module)s: %(message)s',
        }},
    'handlers': {
        'logfile': {
            'class': 'logging.handlers.RotatingFileHandler',
            'filename': 'logs/api.log',
            'maxBytes': 10000000,
            'backupCount': 10,
            'formatter': 'default',
            'level': 'INFO'
        },
        'logfileDebug': {
            'class': 'logging.FileHandler',
            'level': 'DEBUG',
            'formatter': 'default',
            'filename': 'logs/api-debug.log',
            'mode': 'w',
            'filters': ['debug_filter']
        },
        'stdout': {
            'class': 'logging.StreamHandler',
            'stream': 'ext://sys.stdout',
            'formatter': 'default',
            'level': 'WARNING'
        }
    },
    'filters': {
        'debug_filter': {
            '()': LogDebugFilter
        }
    },
    'root': {
        'level': 'DEBUG',
        'handlers': ['logfile', 'stdout']
    }
}

if DEBUG:
    dict_config["root"]["handlers"].append('logfileDebug')