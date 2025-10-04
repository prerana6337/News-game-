# News Quiz Game

A fun and interactive quiz game that generates questions from real-time news stories. Test your knowledge about current events!

## Features

- Real-time news questions from various categories
- Multiple-choice answers
- Score tracking
- Links to read full articles
- Mobile-responsive design

## Setup Instructions

1. **Get a NewsAPI Key**
   - Visit [NewsAPI](https://newsapi.org/) and sign up for a free API key
   - Create a `.env` file in the project root and add your API key:
     ```
     NEWS_API_KEY=your_api_key_here
     ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Application**
   ```bash
   python app.py
   ```

4. **Open in Browser**
   - Visit `http://localhost:5000` in your web browser

## How to Play

1. Read the question carefully
2. Click on the answer you think is correct
3. See if you're right and track your score
4. Click "Next Question" to continue
5. Click on the article link to read more about the news story

## Technologies Used

- Python 3
- Flask (Backend)
- NewsAPI (News Data)
- HTML/CSS/JavaScript (Frontend)
- Newspaper3k (Article Extraction)

## Note

This application uses the free tier of NewsAPI, which has some limitations on the number of requests you can make per day. For personal use, the free tier should be sufficient.
