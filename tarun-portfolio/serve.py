#!/usr/bin/env python3
"""Local preview server for the portfolio, with caching turned off.

Unlike `python -m http.server`, every response carries no-store headers, so a
plain reload always fetches the file from disk. Edit a file, hit reload, see the
change -- no Ctrl+F5, no ?v=N query strings.

    python serve.py                      # http://localhost:8787
    python serve.py --port 9000          # another port
    python serve.py --dir ..             # serve a different folder
    python serve.py --bind 0.0.0.0       # reachable from other machines
"""
import argparse
import os
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer


class NoCacheHandler(SimpleHTTPRequestHandler):
    """SimpleHTTPRequestHandler that forbids caching on every response."""

    def end_headers(self):
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate, max-age=0")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        super().end_headers()

    def log_message(self, fmt, *args):
        sys.stderr.write("%s  %s\n" % (self.log_date_time_string(), fmt % args))


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--port", type=int, default=8787, help="port to listen on (default: 8787)")
    p.add_argument("--dir", default=here, help="folder to serve (default: this script's folder)")
    p.add_argument("--bind", default="127.0.0.1",
                   help="address to bind (default: 127.0.0.1; use 0.0.0.0 to expose on the LAN)")
    args = p.parse_args()

    root = os.path.abspath(args.dir)
    if not os.path.isdir(root):
        p.error("not a directory: %s" % root)

    handler = lambda *a, **kw: NoCacheHandler(*a, directory=root, **kw)
    server = ThreadingHTTPServer((args.bind, args.port), handler)

    print("Serving %s" % root)
    print("  http://localhost:%d/          caching disabled - plain reload is enough" % args.port)
    print("  Ctrl+C to stop")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nstopped")
        server.server_close()


if __name__ == "__main__":
    main()
