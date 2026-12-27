#!/usr/bin/env python3
"""Preview the built site locally. Standard library only.

Usage (from the project root):
    python serve_site.py
    python serve_site.py 8080
"""
from __future__ import annotations

import functools
import http.server
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self) -> None:  # no stale previews while editing
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, *args, **kwargs) -> None:  # shorter console output
        sys.stderr.write("%s - %s\n" % (self.address_string(), args[0] % args[1:]))


def main() -> None:
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    handler = functools.partial(Handler, directory=str(ROOT))
    with http.server.ThreadingHTTPServer(("127.0.0.1", port), handler) as server:
        print(f"The 90-Mile Ledger is running at http://127.0.0.1:{port}/")
        print("Press Ctrl+C to stop.")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nStopped.")


if __name__ == "__main__":
    main()
