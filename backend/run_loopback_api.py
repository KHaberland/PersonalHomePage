"""Локальный Django API только на loopback: 127.0.0.1 и ::1, порт 8000."""

from __future__ import annotations

import os
import socket
import sys
import threading
from socketserver import ThreadingMixIn
from wsgiref.simple_server import WSGIRequestHandler, WSGIServer


class ThreadingWSGIServer(ThreadingMixIn, WSGIServer):
    daemon_threads = True
    allow_reuse_address = True


class ThreadingWSGIServerV6(ThreadingWSGIServer):
    address_family = socket.AF_INET6

    def server_bind(self):
        self.socket.setsockopt(socket.IPPROTO_IPV6, socket.IPV6_V6ONLY, 1)
        super().server_bind()


class QuietHandler(WSGIRequestHandler):
    def log_message(self, format, *args):
        sys.stderr.write("%s - %s\n" % (self.address_string(), format % args))


def serve(httpd: WSGIServer, label: str) -> None:
    print(f"Loopback API on {label}", flush=True)
    httpd.serve_forever()


def main() -> None:
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    from django.conf import settings
    from django.contrib.staticfiles.handlers import StaticFilesHandler
    from django.core.wsgi import get_wsgi_application

    application = get_wsgi_application()
    if settings.DEBUG:
        application = StaticFilesHandler(application)

    httpd_v4 = ThreadingWSGIServer(("127.0.0.1", 8000), QuietHandler)
    httpd_v4.set_app(application)

    httpd_v6 = ThreadingWSGIServerV6(("::1", 8000), QuietHandler)
    httpd_v6.set_app(application)

    threads = [
        threading.Thread(
            target=serve, args=(httpd_v4, "http://127.0.0.1:8000"), daemon=True
        ),
        threading.Thread(
            target=serve, args=(httpd_v6, "http://[::1]:8000"), daemon=True
        ),
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()


if __name__ == "__main__":
    main()
