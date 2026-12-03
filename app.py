"""Aplicación web para la práctica de entrega continua."""
from flask import Flask, jsonify, render_template

app = Flask(__name__)


@app.get('/')
def inicio():
    return render_template('index.html')


@app.get('/health')
def estado():
    return jsonify(status='ok', service='hola-mundo-devops', version='1.0.0')


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8080)
