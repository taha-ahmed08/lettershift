from datetime import datetime, timezone
from functools import lru_cache
from secrets import token_hex
from flask import Flask, jsonify, render_template, request
from engine import WORDS, valid_move, shortest_path, puzzle

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 4096

@lru_cache(maxsize=8)
def daily(day):
    return puzzle(day, 'daily')

@app.get('/')
def index():
    return render_template('index.html')

@app.get('/api/daily')
def get_daily():
    response = jsonify(daily(datetime.now(timezone.utc).date().isoformat()))
    response.headers['Cache-Control'] = 'no-store'
    return response

@app.get('/api/practice')
def practice():
    response = jsonify(puzzle(token_hex(12), 'practice'))
    response.headers['Cache-Control'] = 'no-store'
    return response

@app.post('/api/move')
def move():
    data = request.get_json(silent=True) or {}
    if not isinstance(data, dict): return jsonify(error='Invalid request.'), 400
    current, word = (str(data.get(k,'')).strip().lower() for k in ('current','word'))
    if current not in WORDS: return jsonify(error='Invalid starting word.'),400
    if len(word)!=4 or not word.isascii() or not word.isalpha(): return jsonify(error='Enter exactly four letters.'),400
    if sum(a!=b for a,b in zip(current,word))!=1: return jsonify(error='Change exactly one letter.'),400
    if not valid_move(current,word): return jsonify(error='Not in our English word list.'),400
    return jsonify(word=word)

@app.post('/api/hint')
def hint():
    data=request.get_json(silent=True) or {}
    if not isinstance(data,dict): return jsonify(error='Invalid request.'),400
    path=shortest_path(str(data.get('current','')).lower(),str(data.get('target','')).lower())
    if not path or len(path)<2: return jsonify(error='No next move available.'),400
    return jsonify(word=path[1],remaining=len(path)-1)

@app.get('/health')
def health(): return {'status':'ok'}

if __name__=='__main__': app.run(port=5000)
