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
            proofs = root.parent / 'reader-proofs'
            proofs.mkdir(exist_ok=True)
            for name, page in [('home', 'index.html'), ('lesson', 'guides/01-foundations.html'),
                               ('project', 'guides/first-project.html')]:
                for width, height in [(1360, 1050), (390, 1020)]:
                    subprocess.run([
                        'google-chrome', '--headless', '--disable-gpu', '--hide-scrollbars',
                        '--no-first-run', '--user-data-dir=' + profile,
                        f'--window-size={width},{height}', '--virtual-time-budget=3000',
                        f'--screenshot={proofs}/{name}-{width}.png',
                        f'http://127.0.0.1:{server.server_port}/{page}'
                    ], timeout=35, check=True, capture_output=True)
        finally:
            server.shutdown()
finally:
    test.unlink()
