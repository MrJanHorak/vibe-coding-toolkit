"""Exercise the built reader in headless Chrome on CI, outside the published files."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
import subprocess

root = Path(__file__).resolve().parents[1] / '_site'
test = root / 'reader-test.html'
test.write_bytes(Path(__file__).with_name('check.html').read_bytes())
try:
    with TemporaryDirectory() as profile, ThreadingHTTPServer(
        ('127.0.0.1', 0), partial(SimpleHTTPRequestHandler, directory=str(root))
    ) as server:
        Thread(target=server.serve_forever, daemon=True).start()
        try:
            result = subprocess.run([
                'google-chrome', '--headless', '--disable-gpu', '--user-data-dir=' + profile,
                '--virtual-time-budget=30000', '--dump-dom',
                f'http://127.0.0.1:{server.server_port}/reader-test.html'
            ], capture_output=True, text=True, timeout=75, check=True)
            report = result.stdout.split('<pre id="log">')[-1].split('</pre>')[0]
            print(report)
            if not report.endswith('Complete'):
                raise RuntimeError('Browser checks did not finish successfully')
        finally:
            server.shutdown()
finally:
    test.unlink()
