import requests
import random
import time
import pandas as pd
from bs4 import BeautifulSoup
from fake_useragent import UserAgent

with open("names.txt") as f:
    names = [n.strip() for n in f if n.strip()]

try:
    with open("proxies.txt") as f:
        proxies = [p.strip() for p in f if p.strip()]
except:
    proxies = []

QUERY_TEMPLATE = '"{}" "@gmail.com" "+1" (Accountant OR Manager OR Architect OR Trader OR Coach OR Import OR Export OR Banker OR Wholesale OR Executive OR Pastor)'

RESULTS_PER_QUERY = 50
DELAY_MIN = 5
DELAY_MAX = 10

ua = UserAgent()

def get_proxy():
    if not proxies:
        return None
    p = random.choice(proxies)
    return {"http": p, "https": p}

def google_search(query, start=0):

    url = "https://www.google.com/search"

    headers = {
        "User-Agent": ua.random
    }

    params = {
        "q": query,
        "start": start
    }

    try:
        r = requests.get(
            url,
            headers=headers,
            params=params,
            proxies=get_proxy(),
            timeout=15
        )

        soup = BeautifulSoup(r.text, "html.parser")

        links = []

        for a in soup.select("a"):
            href = a.get("href")

            if href and "/url?q=" in href:
                link = href.split("/url?q=")[1].split("&")[0]
                if "google" not in link:
                    links.append(link)

        return links

    except Exception as e:
        print("Error:", e)
        return []

all_links = set()

for name in names:

    query = QUERY_TEMPLATE.format(name)

    print("Searching:", query)

    for start in range(0, RESULTS_PER_QUERY, 10):

        links = google_search(query, start)

        for link in links:
            all_links.add(link)

        time.sleep(random.uniform(DELAY_MIN, DELAY_MAX))

df = pd.DataFrame({"url": list(all_links)})
df.to_csv("output/leads.csv", index=False)

print("Done!")
print("Total URLs:", len(all_links))
