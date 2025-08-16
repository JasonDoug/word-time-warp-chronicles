from flask import Flask, render_template, request
import os

app = Flask(__name__)

def analyze_text(text):
    """Performs basic text analysis."""
    word_count = len(text.split())
    sentence_count = text.count('.') + text.count('!') + text.count('?')
    paragraph_count = text.count('\n\n') + 1
    return {
        'word_count': word_count,
        'sentence_count': sentence_count,
        'paragraph_count': paragraph_count
    }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    if 'file' not in request.files:
        return "No file part"
    file = request.files['file']
    if file.filename == '':
        return 'No selected file'
    if file:
        text = file.read().decode('utf-8')
        analysis = analyze_text(text)
        return render_template('results.html', analysis=analysis)

if __name__ == '__main__':
    app.run(debug=True)
