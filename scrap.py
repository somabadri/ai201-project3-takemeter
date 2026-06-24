import pandas as pd
import requests

headers = {
    "User-Agent": "Mozilla/5.0"
}

posts = []
after = None

while len(posts) < 500:
    url = "https://www.reddit.com/r/HIMYM/top.json"
    params = {
        "limit": 100,
        "after": after,
        "t": "all"
    }

    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()

    data = response.json()["data"]

    for post in data["children"]:
        title = post["data"].get("title", "")
        selftext = post["data"].get("selftext", "")

        text = title
        if selftext:
            text += "\n\n" + selftext

        posts.append(text)

        if len(posts) >= 500:
            break

    after = data.get("after")

    if not after:
        break

df = pd.DataFrame({
    "text": posts[:500],
    "label": [""] * min(500, len(posts))
})

df.to_csv("himym_posts.csv", index=False)
print(f"Saved {len(df)} posts to himym_posts.csv")