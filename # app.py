# app_fixed.py
from flask import Flask, jsonify
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

app = Flask(__name__)

# Tạo session với retry policy
session = requests.Session()
retries = Retry(total=2, backoff_factor=0.5, status_forcelist=[502, 503, 504])
session.mount('https://', HTTPAdapter(max_retries=retries))

@app.route('/fetch-external')
def fetch_external():
    # FIX: đặt timeout ngắn (ví dụ 3s) và dùng session với retry
    try:
        resp = session.get('https://httpbin.org/delay/10', timeout=3)
        return jsonify({
            'status_code': resp.status_code,
            'text': resp.text[:200]
        })
    except requests.Timeout:
        return jsonify({'error': 'Upstream request timed out'}), 504
    except requests.RequestException as e:
        return jsonify({'error': 'Upstream request failed', 'detail': str(e)}), 502

if __name__ == '__main__':
    app.run(debug=True, port=5000)
