# app.py
from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route('/fetch-external')
def fetch_external():
    # BUG: không đặt timeout => nếu external API chậm, request sẽ treo (block)
    resp = requests.get('https://httpbin.org/delay/10')  # simulates 10s delay
    return jsonify({
        'status_code': resp.status_code,
        'text': resp.text[:200]
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)