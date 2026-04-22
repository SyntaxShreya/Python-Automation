import requests
import sys

# Ensure the terminal handles Unicode characters correctly
sys.stdout.reconfigure(encoding='utf-8')

r = requests.get('https://newsapi.org/v2/everything?qInTitle=stock%20market&from=2026-02-26&to=2026-03-26&sortBy=popularity&language=en&apiKey=64c753faa3d743518511fba868681b0c')
content = r.json()
print(type(content))
print(content['articles'][0]['title'])