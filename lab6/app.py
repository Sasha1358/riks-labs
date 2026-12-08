import os
from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    msg = os.getenv('APP_MESSAGE', 'Hello from Flask app on Kubernetes by Oleksandra!')
    return f"<h1>{msg}</h1><p>Version: 2.0 (Updated via kubectl set image)</p>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
