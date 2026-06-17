from flask import Flask, request, jsonify, redirect, url_for

app = Flask(__name__)

@app.route('/')
def index():
    name = request.args.get('name', 'andrewvilcacundo')
    return redirect(url_for('hello', name=name))

@app.route('/hello')
def hello():
    name = request.args.get('name', 'andrewvilcacundo')
    return jsonify({
        "message": f"Hola {name} desde Docker"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)