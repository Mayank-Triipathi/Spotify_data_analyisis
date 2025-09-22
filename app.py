from flask import Flask, render_template,request,redirect, url_for
app = Flask(__name__)
import joblib
import pandas as pd
import os
import uuid
model = joblib.load("model\\saved_model.pkl")


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/study')
def study():
    return "<h2>Here we will study what makes a song popular 📊</h2>"

@app.route('/analyze')
def analyze():
    return render_template('analyze.html')

UPLOAD_FOLDER = 'website\\uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/upload', methods=['POST'])
def upload_song():
    if 'songfile' not in request.files:
        return "No file part", 400
    
    file = request.files['songfile']
    
    if file.filename == '':
        return "No selected file", 400
    
    unique_id = uuid.uuid4().hex
    filename = f"{unique_id}_{file.filename}"

    file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)

    file.save(file_path)
    
    return f"File uploaded successfully! Saved as {filename}"


if (__name__ == "__main__"):
    app.run(debug=True)