#!/usr/bin/env python3
"""Range-capable static server for local preview.

`python3 -m http.server` does not implement HTTP Range requests, so browsers
treat the MP4s as unseekable and the workbench's frame stepping / scrubbing
does nothing. This server adds single-range support:

    cd web && npm run dev              # workbench dev server on :5173
    npm run build:site                 # Vite build + assemble ../dist
    python3 scripts/serve.py 8010 --root dist
    # http://localhost:8010/
"""

import http.server
import os
import re
import socketserver
import sys
from functools import partial

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RANGE_RE = re.compile(r"bytes=(\d*)-(\d*)")


class Handler(http.server.SimpleHTTPRequestHandler):
    def _blocked(self, path):
        rel = os.path.relpath(path, self.directory)
        parts = rel.split(os.sep)
        return (
            rel == ".."
            or rel.startswith(".." + os.sep)
            or parts[0] in {"local", ".git"}
            or any(part.startswith(".") for part in parts if part not in {".", ".."})
        )

    def end_headers(self):
        self.send_header("Accept-Ranges", "bytes")
        super().end_headers()

    def _not_satisfiable(self, size):
        self.send_response(416)
        self.send_header("Content-Range", f"bytes */{size}")
        self.send_header("Content-Length", "0")
        self.end_headers()
        return None

    def send_head(self):
        self._range = None
        path = self.translate_path(self.path)
        if self._blocked(path):
            self.send_error(403, "Forbidden")
            return None
        header = self.headers.get("Range")
        if not header:
            return super().send_head()
        if os.path.isdir(path):
            return super().send_head()
        try:
            f = open(path, "rb")
        except OSError:
            self.send_error(404, "File not found")
            return None
        size = os.fstat(f.fileno()).st_size
        m = RANGE_RE.fullmatch(header.strip())
        if not m:
            f.close()
            return self._not_satisfiable(size)
        first, last = m.groups()
        if first == "":
            if last == "":
                f.close()
                return self._not_satisfiable(size)
            length = min(int(last), size)
            start, end = size - length, size - 1
        else:
            start = int(first)
            end = min(int(last), size - 1) if last else size - 1
        if start >= size or start > end:
            f.close()
            return self._not_satisfiable(size)
        self.send_response(206)
        self.send_header("Content-Type", self.guess_type(path) or "application/octet-stream")
        self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        self.send_header("Content-Length", str(end - start + 1))
        self.send_header("Last-Modified", self.date_time_string(os.fstat(f.fileno()).st_mtime))
        self.end_headers()
        f.seek(start)
        self._range = (f, end - start + 1)
        return f

    def copyfile(self, source, outputfile):
        if not self._range:
            return super().copyfile(source, outputfile)
        _f, remaining = self._range
        while remaining > 0:
            chunk = source.read(min(64 * 1024, remaining))
            if not chunk:
                break
            outputfile.write(chunk)
            remaining -= len(chunk)


class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


def main():
    args = sys.argv[1:]
    root = ROOT
    if "--root" in args:
        index = args.index("--root")
        root = os.path.abspath(args[index + 1])
        del args[index : index + 2]
    port = int(args[0]) if args else 8010
    handler = partial(Handler, directory=root)
    with Server(("127.0.0.1", port), handler) as httpd:
        print(f"Serving {root} at http://localhost:{port}/ (Range enabled)")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
