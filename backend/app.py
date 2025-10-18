from flask import Flask, request, session, jsonify
from dotenv import load_dotenv
import os
import random
from flask_cors import CORS

load_dotenv() # loads .env file in environment variable

app = Flask(__name__)

secret_key = os.getenv('API_KEY')
if not secret_key:
    secret_key = os.urandom(24)
app.secret_key = secret_key

CORS(app, supports_credentials=True, origins=["http://localhost:5174"])

@app.after_request
def add_cors_headers(response):
    response.headers['Access-Control-Allow-Credentials'] = 'true'
    response.headers['Access-Control-Allow-Origin'] = 'http://localhost:5174'
    response.headers['Access-Control-Allow-Headers'] = 'Content-Type'
    response.headers['Access-Control-Allow-Methods'] = 'GET,POST,OPTIONS'
    return response

@app.route('/', methods = ['POST'])
def start_game():
    session['number'] = random.randint(1, 100)
    session['attempts'] = 0
    # print session values to console for debugging
    #print("Session values at start_game:", dict(session))
    return jsonify({'msg':'Game started!'})

@app.route('/guess', methods = ['POST'])
def guess_number():
    data = request.get_json(silent=True)
    if not data or 'guess' not in data:
        return jsonify({'error': 'Missing guess'}), 400
    
    try:
        guess_val = int(data['guess'])
    except (ValueError, TypeError):
        return jsonify({'error': 'Invalid guess'}), 400
    

    target = session.get('number')
    #print("target=",target)
    if target is None:
        return jsonify({'error': 'Game not Started'}), 400
    
    session['attempts'] = session.get('attempts', 0) + 1

    if guess_val < target:
        return jsonify({'result': 'Too Low'})
    elif guess_val > target:
        return jsonify({'result': 'Too High'})
    else:
        attempts = session.get('attempts', 0)
        return jsonify({'result': 'Correct', 'attempts': attempts})

# @app.route('/')
# def hello_world():
#     return "Hello World 2"

if __name__ == "__main__":
    app.run()