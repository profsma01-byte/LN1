#!/usr/bin/env python3
"""Serve the lecture locally with single HTTP byte ranges for MP4 seeking."""
from __future__ import annotations

import argparse
import os
import re
from datetime import datetime, timezone
from email.utils import formatdate, parsedate_to_datetime
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
RANGE = re.compile(r'bytes=(\d*)-(\d*)', re.IGNORECASE)


class LectureHandler(SimpleHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map, '.vtt': 'text/vtt', '.mp4': 'video/mp4'}

    def end_headers(self) -> None:
        self.send_header('Accept-Ranges', 'bytes')
        super().end_headers()

    def send_head(self):
        range_header = self.headers.get('Range')
        if not range_header:
            return super().send_head()
        path = self.translate_path(urlsplit(self.path).path)
        if not os.path.isfile(path):
            return super().send_head()
        try:
            file = open(path, 'rb')
        except OSError:
            self.send_error(404, 'File not found')
            return None
        size = os.fstat(file.fileno()).st_size
        modified = os.fstat(file.fileno()).st_mtime
        condition = self.headers.get('If-Range')
        if condition:
            try:
                if parsedate_to_datetime(condition) < datetime.fromtimestamp(int(modified), timezone.utc):
                    file.close()
                    return super().send_head()
            except (ValueError, TypeError, OverflowError):
                file.close()
                return super().send_head()
        match = RANGE.fullmatch(range_header.strip())
        start = end = None
        if match:
            first, last = match.groups()
            if first:
                start = int(first)
                end = int(last) if last else size - 1
            elif last:
                start = max(0, size - int(last))
                end = size - 1
        if start is None or start >= size or end < start:
            file.close()
            self.send_response(416)
            self.send_header('Content-Range', f'bytes */{size}')
            self.send_header('Content-Length', '0')
            self.end_headers()
            return None
        end = min(end, size - 1)
        file.seek(start)
        self.send_response(206)
        self.send_header('Content-Type', self.guess_type(path))
        self.send_header('Content-Range', f'bytes {start}-{end}/{size}')
        self.send_header('Content-Length', str(end - start + 1))
        self.send_header('Last-Modified', formatdate(modified, usegmt=True))
        self.end_headers()
        if self.command == 'HEAD':
            file.close()
            return None
        return _RangeFile(file, end - start + 1)


class _RangeFile:
    def __init__(self, file, remaining):
        self.file = file
        self.remaining = remaining

    def read(self, size=-1):
        if self.remaining <= 0:
            return b''
        data = self.file.read(min(size, self.remaining) if size >= 0 else self.remaining)
        self.remaining -= len(data)
        return data

    def close(self):
        self.file.close()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('port', nargs='?', type=int, default=4173)
    parser.add_argument('--bind', default='0.0.0.0')
    args = parser.parse_args()
    with ThreadingHTTPServer((args.bind, args.port), partial(LectureHandler, directory=str(ROOT))) as server:
        print(f'Serving IENRL.901 at http://{args.bind}:{args.port}', flush=True)
        server.serve_forever()


if __name__ == '__main__':
    main()
