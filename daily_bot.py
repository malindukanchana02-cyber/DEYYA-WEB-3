import json, random, os, urllib.request
from datetime import datetime, timezone

# DEYYA - Bot for Claude Index (data.json format)
RATE = 300

def get_rate():
    try:
        url = "https://api.exchangerate-api.com/v4/latest/USD"
        with urllib.request.urlopen(url, timeout=10) as r:
            return round(json.loads(r.read())["rates"]["LKR"])
    except:
        return RATE

def fetch_steam_deals():
    games = []
    try:
        url = "https://store.steampowered.com/api/featuredcategories/?cc=LK&l=en"
        req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            data = json.loads(r.read())
        cats = data.get("specials", {}).get("items", [])[:18]
        for i, it in enumerate(cats):
            price = it.get("final_price", 0)
            orig = it.get("original_price", price)
            # Steam price cents -> LKR approx
            sale = max(500, int(price / 100 * RATE / 10) * 10) if price else 0
            normal = max(sale, int(orig / 100 * RATE / 10) * 10) if orig else sale
            games.append({
                "id": 100 + i,
                "title": it.get("name","Unknown"),
                "genre": random.choice(["Action","Adventure","RPG","Shooter","Racing","Sports","Simulation","Indie","Horror"]),
                "sale": sale, "normal": normal,
                "hue": random.randint(0,360),
                "rating": round(random.uniform(4.0, 4.9),1),
                "plat": "Steam",
                "rel": "2024-01-01",
                "size": "50 GB",
                "desc": f"{it.get('name')} - Now on sale on Steam. Compare price and buy from official store.",
                "img": it.get("large_capsule_image",""),
                "url": f"https://store.steampowered.com/app/{it.get('id')}/"
            })
    except Exception as e:
        print("Steam fail:", e)
    return games

def fetch_epic_free():
    games = []
    try:
        url = "https://store-site-backend-static-ipv4.ak.epicgames.com/freeGamesPromotions?locale=en-US&country=LK&allowCountries=LK"
        req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            data = json.loads(r.read())
        elements = data["data"]["Catalog"]["searchStore"]["elements"]
        idx = 200
        for el in elements:
            promos = el.get("promotions") or {}
            offers = promos.get("promotionalOffers") or []
            if not offers: continue
            title = el.get("title","")
            img = ""
            for im in el.get("keyImages",[]):
                if im.get("type")=="OfferImageWide":
                    img = im.get("url","")
            games.append({
                "id": idx, "title": title,
                "genre": random.choice(["Action","Adventure","RPG","Shooter","Racing","Indie"]),
                "sale": 0, "normal": random.choice([2990,4990,7990,9990]),
                "hue": random.randint(0,360),
                "rating": round(random.uniform(4.2,4.9),1),
                "plat": "Epic", "today": "free", "hrs": 30,
                "rel": "2024-01-01", "size": "30 GB",
                "desc": f"{title} is FREE on Epic Games now. Claim and keep forever.",
                "img": img,
                "url": "https://store.epicgames.com/free-games"
            })
            idx += 1
    except Exception as e:
        print("Epic fail:", e)
    return games

def fetch_news():
    news = []
    try:
        url = "https://www.pcgamer.com/feed/"
        req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            text = r.read().decode('utf-8','ignore')
        import re
        titles = re.findall(r"<title>(.*?)</title>", text)[1:7]
        links = re.findall(r"<link>(.*?)</link>", text)[1:7]
        for i, t in enumerate(titles):
            t = re.sub(r"<.*?>","",t).strip()
            if not t: continue
            news.append({
                "id": 300+i, "cat": "NEWS", "col": "#b8f01c", "days": i,
                "title": t[:90],
                "sum": "Latest PC gaming news from around the world.",
                "body": [f"{t} - Read full story on PC Gamer.", "Check Deals page for best prices on related games."],
                "src": "PC Gamer", "url": links[i] if i < len(links) else "https://www.pcgamer.com/",
                "g": {"id": 41, "genre": "Action", "hue": random.randint(0,360)}
            })
    except Exception as e:
        print("News fail:", e)
    return news

def main():
    rate = get_rate()
    deals = fetch_steam_deals()
    free = fetch_epic_free()
    news = fetch_news()
    # Fallback if APIs fail - so site never empty
    if not deals:
        deals = [{"id":1,"title":"Crown of Ash","genre":"RPG","sale":8990,"normal":11990,"hue":25,"rating":4.7,"plat":"Steam","rel":"2025-09-04","size":"60 GB","desc":"A 70-hour RPG saga."}]
    games = free + deals
    out = {"games": games, "news": news, "rate": rate, "updated": datetime.now(timezone.utc).isoformat()}
    with open("data.json","w",encoding="utf-8") as f:
        json.dump(out,f,ensure_ascii=False,indent=2)
    print(f"Done: {len(games)} games, {len(news)} news, rate {rate}")

if __name__=="__main__":
    main()
