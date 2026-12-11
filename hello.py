import json
import time

import redis
from flask import Flask

app = Flask(__name__)
r = redis.Redis(host='redis-server', port=6379, decode_responses=True)


@app.route("/")
def say_hello():
    data = r.get('home')
    if data is not None:
        data = json.loads(data)
        # 600 seconds == 10 minutes
        if time.time() - data['time'] <= 600:
            return data['html']
    data = '<p>Welcome! I am a Flask app!</p><p><a href="/about">About</a> | <a href="https://www.python.org">Python</a> | <a href="/contact">Contact</a></p>'
    r.set('home', json.dumps({
        'html': data,
        'time': time.time()
    }))
    return data


@app.route("/about")
def about():
    data = r.get('about')
    if data is not None:
        data = json.loads(data)
        # 600 seconds == 10 minutes
        if time.time() - data['time'] <= 600:
            return data['html']
    data = '<p>This is a Flask app built for the DevOps lab. It runs on the <a href="https://flask.palletsprojects.com/">Flask</a> web framework.</p><p><a href="/">Home</a></p>'
    r.set('about', json.dumps({
        'html': data,
        'time': time.time()
    }))
    return data


@app.route("/contact")
def contact():
    data = r.get('contact')
    if data is not None:
        data = json.loads(data)
        # 600 seconds == 10 minutes
        if time.time() - data['time'] <= 600:
            return data['html']
    data = '<p>Contact me at: christianbrill2005@gmail.com</p><p><a href="/">Home</a></p>'
    r.set('contact', json.dumps({
        'html': data,
        'time': time.time()
    }))
    return data
