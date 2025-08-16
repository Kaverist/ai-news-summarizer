from flask import Flask, render_template, request
from newsapi import NewsApiClient
from summarizer import summarize_text

app = Flask(__name__)

NEWSAPI_KEY = "e74c1452ba084369b81fa69f51716529"  # <-- Replace with your NewsAPI key
newsapi = NewsApiClient(api_key=NEWSAPI_KEY)

CATEGORIES = ['business', 'entertainment', 'health', 'science', 'sports', 'technology']

@app.route('/', methods=['GET', 'POST'])
def index():
    selected_category = request.form.get('category', 'technology')
    articles = newsapi.get_top_headlines(category=selected_category, language='en', country='us')['articles']
    summarized_articles = []
    for art in articles[:5]:  # Top 5 articles
        summary = summarize_text(art.get('description') or art.get('content') or art.get('title'))
        summarized_articles.append({
            'title': art['title'],
            'url': art['url'],
            'summary': summary,
            'source': art['source']['name']
        })
    return render_template('index.html', categories=CATEGORIES, selected=selected_category, articles=summarized_articles)

if __name__ == '__main__':
    app.run(debug=True)
