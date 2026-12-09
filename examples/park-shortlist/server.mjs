// Small practice server: serves only these three files on this device.
import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';

const files = {
  '/': ['index.html', 'text/html; charset=utf-8'],
  '/style.css': ['style.css', 'text/css; charset=utf-8'],
  '/app.js': ['app.js', 'text/javascript; charset=utf-8'],
};
const server = createServer(async (req, res) => {
  // Match the path only, so links such as /?ref=newsletter still load the page.
  const { pathname } = new URL(req.url, 'http://127.0.0.1');
  const file = files[pathname];
  if (req.method !== 'GET' || !file) { res.writeHead(404).end('Not found'); return; }
  try {
    const data = await readFile(new URL(file[0], import.meta.url));
    res.writeHead(200, { 'Content-Type': file[1] }).end(data);
  } catch {
    res.writeHead(500).end('Could not read the practice file.');
  }
});
server.on('error', () => { console.error('Could not start the practice server. Port 8000 may already be in use.'); process.exitCode = 1; });
server.listen(8000, '127.0.0.1', () => console.log('Practice page: http://127.0.0.1:8000/  (Ctrl+C to stop)'));
