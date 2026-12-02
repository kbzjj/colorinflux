#!/usr/bin/env python3
"""Serve this standalone Rankup copy with Framer-compatible media ranges.

The template uses root-relative asset paths, so it must be opened through a
server rooted at this directory. No npm packages or template-center files are
required.
"""
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from io import BytesIO
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
import re
import threading
import webbrowser

DEFAULT_PORT = 4191


class StaticHandler(SimpleHTTPRequestHandler):
    """Static preview with clean routes and byte ranges for original videos."""

    def log_message(self, fmt, *args):
        if args and str(args[1] if len(args) > 1 else '') not in ('200', '206', '304'):
            super().log_message(fmt, *args)

    def translate_path(self, path):
        result = Path(super().translate_path(path))
        root = Path(self.directory).resolve()
        if not result.resolve().is_relative_to(root):
            return str(root / '__not_found__')
        if result.is_dir() and (result / 'index.html').is_file():
            return str(result / 'index.html')
        if not result.exists() and not result.suffix and (result / 'index.html').is_file():
            return str(result / 'index.html')
        return str(result)

    def guess_type(self, path):
        if path.endswith(('.mjs', '.js')):
            return 'text/javascript'
        return super().guess_type(path)

    def send_head(self):
        path = Path(self.translate_path(self.path))
        if not path.is_file():
            return super().send_head()
        size = path.stat().st_size
        cms_range = parse_qs(urlsplit(self.path).query).get('range') if path.suffix == '.framercms' else None
        if cms_range:
            pieces = []
            for segment in cms_range[0].split(','):
                match = re.fullmatch(r'(\d+)-(\d+)', segment)
                if not match or int(match.group(1)) > int(match.group(2)) or int(match.group(2)) >= size:
                    self.send_error(416)
                    return None
                with path.open('rb') as stream:
                    stream.seek(int(match.group(1)))
                    pieces.append(stream.read(int(match.group(2)) - int(match.group(1)) + 1))
            data = b''.join(pieces)
            self._remaining = len(data)
            self.send_response(200)
            self.send_header('Content-Type', 'application/octet-stream')
            self.send_header('Content-Length', str(len(data)))
            self.end_headers()
            return BytesIO(data)

        start, end = 0, size - 1
        range_header = self.headers.get('Range')
        if range_header:
            match = re.fullmatch(r'bytes=(\d*)-(\d*)', range_header.strip())
            if not match or not size or not any(match.groups()):
                self.send_error(416)
                return None
            left, right = match.groups()
            if left:
                start, end = int(left), min(int(right), size - 1) if right else size - 1
            else:
                start = max(0, size - int(right))
            if start > end or start >= size:
                self.send_response(416)
                self.send_header('Content-Range', 'bytes */' + str(size))
                self.end_headers()
                return None
        stream = path.open('rb')
        stream.seek(start)
        self._remaining = end - start + 1
        self.send_response(206 if range_header else 200)
        self.send_header('Content-Type', self.guess_type(str(path)))
        self.send_header('Content-Length', str(self._remaining))
        self.send_header('Accept-Ranges', 'bytes')
        self.send_header('Cache-Control', 'no-cache')
        if range_header:
            self.send_header('Content-Range', f'bytes {start}-{end}/{size}')
        self.end_headers()
        return stream

    def copyfile(self, source, output):
        remaining = getattr(self, '_remaining', None)
        if remaining is None:
            return super().copyfile(source, output)
        try:
            while remaining > 0:
                chunk = source.read(min(65536, remaining))
                if not chunk:
                    break
                output.write(chunk)
                remaining -= len(chunk)
        except (BrokenPipeError, ConnectionResetError):
            pass


def main():
    parser = argparse.ArgumentParser(description='预览方案11（Influx 独立副本）')
    parser.add_argument('--port', type=int, default=DEFAULT_PORT,
                        help=f'监听端口，默认 {DEFAULT_PORT}')
    parser.add_argument('--host', default='127.0.0.1', help='监听地址，默认 127.0.0.1')
    parser.add_argument('--no-browser', action='store_true', help='启动后不自动打开浏览器')
    args = parser.parse_args()

    handler = partial(StaticHandler, directory=str(Path(__file__).resolve().parent))
    with ThreadingHTTPServer((args.host, args.port), handler) as server:
        url = f'http://{args.host}:{args.port}/'
        print(f'方案11 · Rankup 预览：{url}')
        print('保留此窗口；按 Control+C 停止预览。')
        if not args.no_browser:
            threading.Timer(0.5, lambda: webbrowser.open(url)).start()
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print('\n预览已停止。')
        finally:
            server.server_close()


if __name__ == '__main__':
    main()
