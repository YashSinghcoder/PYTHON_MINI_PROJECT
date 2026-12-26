import requests
query=input("what news you want to check in the  news? : ")
date=input("from which date you want in yy-mm-dd : ")


api="096ee6e74912459e90e7118c3d4b5b46"
url=f"https://newsapi.org/v2/everything?q={query}&from={date}&sortBy=publishedAt&apiKey={api}"
print(url)
r=requests.get(url)
data=r.json()
articles=data["articles"]
i=1
for article in articles:
    print(i ,article["title"])
    print(article["url"])
    print("\n**********************\n")
    i=i+1       