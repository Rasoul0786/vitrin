from .production import *  # noqa: F401,F403

LOGGING.setdefault("loggers", {}).setdefault("django.db.backends", {})[
    "level"
] = "INFO"

DEFAULT_FROM_EMAIL = "staging@vitrinsbz.ir"
