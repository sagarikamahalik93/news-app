import requests as rq

api_key = ""
url = ""
# Make request
request = rq.get(url)

# Get a dictionary with data
content = request.json()

print(content)
print(len(content["articles"]))
print(content["articles"][0]["title"])
print(type(content))

# Access the article titles and description
for article in content["articles"]:
    print(article["title"])