from logging import Filter, DEBUG

class LogDebugFilter(Filter):
    def filter(self, record):
        if record.levelno == DEBUG:
            return True
        else:
            return False