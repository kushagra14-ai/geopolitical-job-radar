import os
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def normalize_input(month_str):
    """
    Task 1: Verifiable normalization function
    Cleans casing, trailing spaces, and maps months to respective seasons.
    """
    if not month_str:
        return "Unknown Season"
        
    cleaned = str(month_str).strip().lower()
    
    spring = ['march', 'april', 'may']
    summer = ['june', 'july', 'august']
    autumn = ['september', 'october', 'november']
    winter = ['december', 'january', 'february']
    
    if cleaned in spring:
        return "Spring"
    elif cleaned in summer:
        return "Summer"
    elif cleaned in autumn:
        return "Autumn"
    elif cleaned in winter:
        return "Winter"
    else:
        return "Unknown Season"

@app.route('/')
def index():
    # Renders your main dashboard template cleanly
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process_data():
    # Structured SDD Endpoint to process incoming user text data safely
    data = request.json or {}
    raw_month = data.get('month', '')
    
    # Run the verifiable validation rule
    detected_season = normalize_input(raw_month)
    
    return jsonify({
        "status": "success",
        "normalized_season": detected_season,
        "message": "Data structured according to specifications."
    })

if __name__ == "__main__":
    app.run(debug=True, port=5000)