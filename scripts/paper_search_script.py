import requests
import feedparser

url = "http://export.arxiv.org/api/query"

print("executing paper search")

params = {
    "search_query": "all:RAG",
    "start": 0,
    "max_results": 10,
    "sortBy": "submittedDate",
    "sortOrder": "descending",
}

response = requests.get(url, params=params)
response.raise_for_status()
print("Response status code:", response.status_code)

feed = feedparser.parse(response.text)

for paper in feed.entries:
    print(paper.title)
    print(paper.summary)
    print(paper.link)
