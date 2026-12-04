import json
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .models import Evidence
from .engines import cyber_priority, allocate_revenue, independent_crosscut

ROOT = Path(__file__).resolve().parents[1]
def build_demo():
    d=json.loads((ROOT/'data/demo.json').read_text())
    Evidence(**d['source'])
    cyber=[dict(r, priority=cyber_priority(r['exposure'],r['impact'],r['control_gap'],r['fit']),evidence=d['source']) for r in d['cyber']]
    r=d['revenue']; total=r['total_usd_m']
    cross=independent_crosscut(total,r['vertical'],r['service'],r['geography'])
    for row in cross: row.update(classification='synthetic',evidence=d['source'])
    return {'notice':d['notice'],'source':d['source'],'cyber':cyber,'revenue':{'company':r['company'],'period':r['period'],'total_usd_m':total,'marginals':{k:allocate_revenue(total,r[k]) for k in ('vertical','service','geography')},'crosscut':cross}}

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/api/demo':
            body=json.dumps(build_demo()).encode(); typ='application/json'
        elif self.path == '/':
            body=(ROOT/'pulseci/dashboard.html').read_bytes(); typ='text/html; charset=utf-8'
        elif self.path == '/health':
            body=b'{"status":"ok"}'; typ='application/json'
        else: self.send_error(404); return
        self.send_response(200); self.send_header('Content-Type',typ); self.send_header('Content-Length',str(len(body))); self.send_header('X-Content-Type-Options','nosniff'); self.end_headers(); self.wfile.write(body)

if __name__ == '__main__':
    print('PulseCI demo: http://127.0.0.1:8000')
    ThreadingHTTPServer(('127.0.0.1',8000),Handler).serve_forever()
