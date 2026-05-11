#!/usr/bin/env python3
"""
PaleManager PWA - Local HTTPS Server
Run: python server.py
Then open the URL shown on your phone browser.
"""
import http.server, ssl, os, sys, socket, subprocess

PORT = 8443
DIR = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=DIR, **kw)
    def log_message(self, fmt, *args):
        print(f"  [{self.address_string()}] {fmt % args}")
    def end_headers(self):
        self.send_header('Cache-Control', 'no-cache')
        super().end_headers()

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"

def gen_cert():
    if os.path.exists('cert.pem') and os.path.exists('key.pem'):
        return True
    print("Generating SSL certificate...")
    cmd = ['openssl','req','-x509','-newkey','rsa:2048',
           '-keyout','key.pem','-out','cert.pem',
           '-days','365','-nodes','-subj','/CN=localhost']
    result = subprocess.run(cmd, capture_output=True)
    if result.returncode == 0:
        print("Certificate created.")
        return True
    print("ERROR: openssl not found. Install OpenSSL.")
    return False

if not gen_cert():
    sys.exit(1)

httpd = http.server.HTTPServer(('0.0.0.0', PORT), Handler)
ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
ctx.load_cert_chain('cert.pem', 'key.pem')
httpd.socket = ctx.wrap_socket(httpd.socket, server_side=True)

ip = get_local_ip()
print()
print("=" * 50)
print("  PaleManager PWA Server")
print("=" * 50)
print(f"  PC:      https://localhost:{PORT}")
print(f"  Telefon: https://{ip}:{PORT}")
print("=" * 50)
print("  NOTE: Browser will show SSL warning.")
print("  Tap 'Advanced' -> 'Proceed to site'")
print("=" * 50)
print("  Press Ctrl+C to stop.\n")

try:
    httpd.serve_forever()
except KeyboardInterrupt:
    print("\nServer stopped.")
