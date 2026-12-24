class ValidationError(ValueError):
    pass


class NotFound(Exception):
    pass


class StaleVersion(Exception):
    pass
