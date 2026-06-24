import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse
import mimetypes
import joblib
import pandas as pd

ROOT = Path(__file__).resolve().parent
MODEL_PATH = ROOT / 'model.joblib'
MODEL = None


def load_model():
    global MODEL
    if MODEL is None:
        MODEL = joblib.load(MODEL_PATH)
    return MODEL


class SalaryPredictionHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path in ('/', '/index.html'):
            self.serve_file('index.html')
        elif parsed.path.startswith('/static/'):
            self.serve_file(parsed.path.lstrip('/'))
        else:
            self.send_error(404)

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path != '/predict':
            self.send_error(404)
            return

        length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(length).decode('utf-8') if length else '{}'

        try:
            data = json.loads(body or '{}')
            experience = float(data.get('experience', 0))
            education = data.get('education', '')
            location = data.get('location', '')

            if not education or not location:
                raise ValueError('Education and location are required.')

            input_df = pd.DataFrame(
                [[experience, education, location]],
                columns=['experience', 'education', 'location'],
            )
            model = load_model()
            prediction = model.predict(input_df)[0]
            payload = {
                'predicted_salary': round(float(prediction), 2),
                'message': 'Salary prediction generated successfully.',
            }
            self.send_json(payload, 200)
        except Exception as exc:
            self.send_json({'error': str(exc)}, 400)

    def serve_file(self, relative_path: str):
        file_path = (ROOT / relative_path).resolve()
        if not str(file_path).startswith(str(ROOT)):
            self.send_error(403)
            return
        if not file_path.exists():
            self.send_error(404)
            return

        content_type, _ = mimetypes.guess_type(str(file_path))
        if content_type is None:
            content_type = 'application/octet-stream'

        self.send_response(200)
        self.send_header('Content-Type', content_type)
        self.end_headers()
        with file_path.open('rb') as handle:
            self.wfile.write(handle.read())

    def send_json(self, payload, status_code):
        body = json.dumps(payload).encode('utf-8')
        self.send_response(status_code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def run_server(host='127.0.0.1', port=8000):
    server = ThreadingHTTPServer((host, port), SalaryPredictionHandler)
    print(f'Serving on http://{host}:{port}')
    server.serve_forever()


if __name__ == '__main__':
    run_server()
