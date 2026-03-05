"""Minimal stdlib-only server to preview the Pomodoro PWA."""
import os, sys
from http.server import SimpleHTTPRequestHandler, HTTPServer

PORT = 3006
POMODORO_DIR = os.path.abspath(os.path.join(
    os.path.dirname(__file__), '..', '..', 'PWA projects', 'p6-pomodoro-focus-timer'
))

class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=POMODORO_DIR, **kwargs)
    def log_message(self, fmt, *args):
        print(fmt % args, flush=True)

if __name__ == '__main__':
    os.chdir(POMODORO_DIR)
    print(f'Serving Pomodoro PWA from: {POMODORO_DIR}')
    print(f'URL: http://localhost:{PORT}/')
    HTTPServer(('', PORT), Handler).serve_forever()
