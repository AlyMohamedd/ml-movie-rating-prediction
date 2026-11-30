from flask import Flask, render_template_string, send_from_directory
from flask_cors import CORS

app = Flask(__name__)
@app.route('/')
def index():
    with open(r"C:\Users\20109\Desktop\ML Project Phase 5\client\client\index.html", "r") as file:
        return render_template_string(file.read())

@app.route('/script.js')
def serve_js():
    return send_from_directory('.', 'script.js') 
if __name__ == '__main__':
    app.run(debug=True, port=5000)
