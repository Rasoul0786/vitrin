from pathlib import Path

from .base import *

DEBUG = True
ALLOWED_HOSTS = ["*"]

EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

SECURE_SSL_REDIRECT = False
SESSION_COOKIE_SECURE = False
CSRF_COOKIE_SECURE = False

# Local non-Docker fallback (e.g. Windows/Linux .venv without Postgres/Redis).
# Set USE_SQLITE=1, or leave DB host as "db" outside Docker, to use SQLite + LocMemCache.
_USE_SQLITE = env.bool("USE_SQLITE", default=False)
_DB_HOST = DATABASES.get("default", {}).get("HOST", "")
if _USE_SQLITE or ((not _DB_HOST or _DB_HOST == "db") and not Path("/.dockerenv").exists()):
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",
        }
    }
    CACHES = {
        "default": {
            "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
            "LOCATION": "vitrin-local-dev",
        }
    }
    SESSION_ENGINE = "django.contrib.sessions.backends.db"

# Active django-debug-toolbar (only when installed)
try:
    import debug_toolbar  # noqa: F401
except ImportError:
    pass
else:
    INSTALLED_APPS += ["debug_toolbar"]
    MIDDLEWARE.insert(0, "debug_toolbar.middleware.DebugToolbarMiddleware")
    INTERNAL_IPS = ["127.0.0.1"]

# لاگینگ پرجزئیات‌تر در لوکال
LOGGING.setdefault("root", {})["level"] = "DEBUG"
LOGGING.setdefault("loggers", {}).setdefault("django", {})["level"] = "DEBUG"
