import requests
from send_email import send_email

topic = 'tesla'

api_key = "942c25ba684d43038d8514999f278a54"

url = ('https://newsapi.org/v2/everything?'
       'q={topic}&from=2025-10-15&sortBy=publishedAt&'
       'apiKey=942c25ba684d43038d8514999f278a54&language=en')

# Make a request
request = requests.get(url)

# Get a dictionary with json
content = request.json()

# Access the description and title
body = "Subject: Today's News" + '\n'
for article in content['articles'][:20]:
    if article['title'] is not None:
        body =(body + article['title'] + '\n'
                + article['description'] + '\n'
                + article['url'] + 2 * '\n')

body = body.encode("utf-8")
send_email(body)

