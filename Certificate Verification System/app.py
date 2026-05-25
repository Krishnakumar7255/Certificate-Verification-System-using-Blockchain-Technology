from flask import Flask, render_template, request
from blockchain import Blockchain
import hashlib
import os

app = Flask(__name__)

blockchain = Blockchain()

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


def generate_file_hash(filepath):
    with open(filepath, "rb") as f:
        file_data = f.read()
        return hashlib.sha256(file_data).hexdigest()


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        file = request.files['certificate']

        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)

        file_hash = generate_file_hash(filepath)

        blockchain.add_block(file_hash)

        return f"Certificate Stored Successfully! Hash: {file_hash}"

    return render_template('upload.html')


@app.route('/verify', methods=['GET', 'POST'])
def verify():
    if request.method == 'POST':
        file = request.files['certificate']

        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)

        file_hash = generate_file_hash(filepath)

        for block in blockchain.chain:
            if block.data == file_hash:
                return "Certificate is VALID"

        return "Certificate is FAKE"

    return render_template('verify.html')


if __name__ == '__main__':
    app.run(debug=True)