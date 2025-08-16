# AI-Powered News Summarizer

Fetches trending news from NewsAPI, summarizes each article using HuggingFace Transformers, and displays them category-wise in a simple web app.

## Features

- Category selection (business, entertainment, health, science, sports, technology)
- Real-time news summarization with BART (facebook/bart-large-cnn)
- Responsive Bootstrap UI

## How to Run

1. Clone repo and install dependencies:
    ```
    pip install -r requirements.txt
    ```
2. Get a free [NewsAPI](https://newsapi.org/) key and replace `"YOUR_NEWSAPI_KEY"` in `app.py`.
3. Run:
    ```
    python app.py
    ```
4. Open [http://localhost:5000](http://localhost:5000) in your browser.

## Demo

![screenshot](screenshot.png)

## Tech Stack

- Python
- Flask
- HuggingFace Transformers
- Bootstrap
- NewsAPI

## Credits

Inspired by OpenAI, HuggingFace, and NewsAPI.