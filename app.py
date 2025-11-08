from flask import Flask, request, jsonify, render_template, redirect, url_for
from scraper import scrape_reviews
from analyzer import summarize_reviews 
from db import get_all_analyses, save_analysis, init_db

init_db() 

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')  # This serves your frontend

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.get_json()
    url = data.get('url')
    if not url:
        return jsonify({'error': 'No URL provided'}), 400

    try:
        reviews = scrape_reviews(url)
        summary, sentiment = summarize_reviews(reviews)

        # ✅ Save the result to the database
        save_analysis(url, summary, sentiment)

        return jsonify({'text': summary, 'sentiment': sentiment})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/dashboard')
def dashboard():
    analyses = get_all_analyses()
    return render_template('dashboard.html', analyses=analyses)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # Handle login logic here (e.g. validate credentials)
        return redirect(url_for('home'))  # Redirect after login
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        # Handle signup logic here (e.g. save user)
        return redirect(url_for('login'))  # Redirect to login
    return render_template('signup.html')

if __name__ == '__main__':
    app.run(debug=True)
