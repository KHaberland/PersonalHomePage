"""
Production WSGI start.

Unix: Gunicorn. Windows: Waitress.
Collectstatic should run before this command.
"""

from __future__ import annotations

import os
import sys


def main() -> None:
    bind = os.getenv("GUNICORN_BIND", "0.0.0.0:8000")
    workers = os.getenv("GUNICORN_WORKERS", "2")

    if os.name == "nt":
        from waitress import serve

        from config.wsgi import application

        host, port = bind.rsplit(":", 1)
        serve(application, host=host, port=int(port))
        return

    os.execvp(
        sys.executable,
        [
            sys.executable,
            "-m",
            "gunicorn",
            "config.wsgi:application",
            "--bind",
            bind,
            "--workers",
            workers,
        ],
    )


if __name__ == "__main__":
    main()
