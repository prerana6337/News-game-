from flask import Flask, render_template, jsonify, request
import os
from dotenv import load_dotenv
import requests
from newspaper import Article, Config
import random
import lxml.html.clean as clean

load_dotenv()

app = Flask(__name__)

# Get your API key from NewsAPI (https://newsapi.org/)
NEWS_API_KEY = os.getenv('NEWS_API_KEY', 'YOUR_NEWS_API_KEY')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_news_quiz')
def get_news_quiz():
    try:
        # Fetch top headlines
        url = f'https://newsapi.org/v2/top-headlines?country=us&apiKey={NEWS_API_KEY}'
        response = requests.get(url)
        data = response.json()
        
        if data['status'] != 'ok' or not data['articles']:
            return jsonify({'error': 'No news articles found'}), 404
        
        # Select a random article
        article = random.choice(data['articles'])
        
        # Get article content
        try:
            news_article = Article(article['url'])
            news_article.download()
            news_article.parse()
            
            # Generate a question based on the article
            question, answer = generate_question(article, news_article.text)
            
            # Get 3 other random answers
            other_articles = [a for a in data['articles'] if a != article]
            other_answers = [a['title'].split(' - ')[0] for a in random.sample(other_articles, min(3, len(other_articles)))]
            
            # Combine and shuffle answers
            all_answers = [answer] + other_answers
            random.shuffle(all_answers)
            
            return jsonify({
                'question': question,
                'answers': all_answers,
                'correct_answer': answer,
                'article_title': article['title'],
                'article_url': article['url']
            })
            
        except Exception as e:
            return jsonify({'error': f'Error processing article: {str(e)}'}), 500
            
    except Exception as e:
        return jsonify({'error': f'Error fetching news: {str(e)}'}), 500

def generate_question(article, article_text):
    # Simple question generation based on article title
    title = article['title']
    parts = title.split(' ')
    
    # Try to find a good candidate word to replace
    candidates = [word for word in parts if len(word) > 3 and word[0].isupper()]
    
    if candidates:
        # Replace the first candidate with 'What' or 'Which'
        answer = random.choice(candidates)
        question = title.replace(answer, '______')
        return f"What/Who is {question}?", answer
    
    # Fallback question
    return f"What is this news about?", title.split(' - ')[0]

if __name__ == '__main__':
    app.run(debug=True)
