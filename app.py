from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/black_holes')
def black_holes():
    return render_template('black_holes.html')

@app.route('/nebulas')
def nebulas():
    return render_template('nebulas.html')

@app.route('/stars')
def stars():
    return render_template('stars.html')

@app.route('/galaxies')
def galaxies():
    return render_template('galaxies.html')

@app.route('/quantum_space')
def quantum_space():
    return render_template('quantum_space.html')

@app.route('/gallery')
def gallery():
    return render_template('gallery.html')

