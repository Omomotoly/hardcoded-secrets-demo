from flask import Flask

app = Flask(__name__)

# Hardcoded secret - never do this in real code!
app.secret_key = 'sk_live_1234567890abcdef1234567890abcdef'

@app.route('/')
def home():
    return 'Hello, World! This app has a hardcoded secret.'

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5555)