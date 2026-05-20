from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello():
    return f"Hello World from Production! DB_URL: {os.getenv('DATABASE_URL')}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000)
