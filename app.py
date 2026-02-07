from flask import Flask, render_template, request, jsonify
from ml_model.bart_model import analyze_compliance
import docx
import logging
import sys
import os

print("Starting application...")  # Debug print

# Configure logging to output to both file and console
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

print("Initializing Flask app...")  # Debug print
app = Flask(__name__)

def extract_text_from_docx(docx_file):
    doc = docx.Document(docx_file)
    return " ".join([p.text for p in doc.paragraphs])

@app.route('/')
def index():
    print("Index route accessed")  # Debug print
    logger.debug("Rendering index page")
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    print("Analyze route accessed")  # Debug print
    logger.debug("Starting analysis")
    if 'file' not in request.files:
        logger.warning("No file in request")
        return render_template('index.html', error='No file uploaded')
    
    file = request.files['file']
    if file.filename == '':
        logger.warning("Empty filename")
        return render_template('index.html', error='No file selected')
        
    if not file.filename.endswith('.docx'):
        logger.warning("Invalid file type")
        return render_template('index.html', error='Please upload a .docx file')
        
    try:
        logger.debug(f"Processing file: {file.filename}")
        text = extract_text_from_docx(file)
        logger.debug("Analyzing text")
        results = analyze_compliance(text)
        logger.debug(f"Analysis complete: {results}")
        return render_template('index.html', results=results)
    except Exception as e:
        logger.error(f"Error during analysis: {str(e)}", exc_info=True)
        return render_template('index.html', error=str(e))

def main():
    try:
        print("Starting main function...")  # Debug print
        logger.info("Starting Flask application")
        app.run(host='127.0.0.1', port=5000, debug=True)
    except Exception as e:
        print(f"Error starting Flask: {e}")  # Debug print
        logger.error(f"Failed to start Flask application: {str(e)}", exc_info=True)
        sys.exit(1)

if __name__ == '__main__':
    print("Script is running as main")  # Debug print
    main()