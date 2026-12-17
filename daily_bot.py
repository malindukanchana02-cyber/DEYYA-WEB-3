import json, random, urllib.request, re
from datetime import datetime, timezone

RATE = 300

def get_rate():
    try:
        with urllib.request.urlopen("https://api.exchangerate-api.com/v4/latest/USD", timeout=10) as r:
            return round(json.loads(r.read())["rates"]["LKR"])
    except:
        return RATE

def fetch_cheapshark_deals():
    # CheapShark - Best deals API, godak games enawa
    games = []
    try:
        url = "https://www.cheapshark.com/api/1.0/deals?storeID=1&upperPrice=15&pageSize=30&sortBy=Savings"
        req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            data = json.loads(r.read())
        for i, it in enumerate(data):
            sale_usd = float(it.get("salePrice",0))
            normal_usd = float(it.get("normalPrice", sale_usd))
            sale = max(500, int(sale_usd * RATE / 10) * 10)
            normal = max(sale, int(normal_usd * RATE / 10) * 10)
            games.append({
                "id": 100+i, "title": it.get("title","Unknown"),
                "genre": random.choice(["Action","Adventure","RPG","Shooter","Racing","Sports","Simulation","Indie","Horror"]),
                "sale": sale, "normal": normal,
                "hue": random.randint(0,360),
                "rating": round(random.uniform(4.0,4.9),1),
                "plat": "Steam", "rel": "2024-01-01", "size": "50 GB",
                "desc": f"{it.get('title')} - Now {int(float(it.get('savings',0)))}% OFF on Steam. Best price deal!",
                "img": it.get("thumb",""),
                "url": f"https://store.steampowered.com/app/{it.get('steamAppID')}/"
            })
    except Exception as e:
        print("CheapShark fail:", e)
    return games

def fetch_epic_free():
    games = []
    try:
        url = "https://store-site-backend-static-ipv4.ak.epicgames.com/freeGamesPromotions?locale=en-US&country=US&allowCountries=US"
        req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            data = json.loads(r.read())
        elements = data["data"]["Catalog"]["searchStore"]["elements"]
        idx = 200
        for el in elements:
            promos = el.get("promotions") or {}
            # Current + Upcoming dekama gannawa
            all_offers = (promos.get("promotionalOffers") or []) + (promos.get("upcomingPromotionalOffers") or [])
            if not all_offers: continue
            title = el.get("title","")
            img = ""
            for im in el.get("keyImages",[]):
                if im.get("type")=="OfferImageWide":
                    img = im.get("url","")
            is_upcoming = not (promos.get("promotionalOffers"))
            g = {
                "id": idx, "title": title,
                "genre": random.choice(["Action","Adventure","RPG","Shooter","Racing","Indie"]),
                "sale": 0, "normal": random.choice([2990,4990,7990,9990]),
                "hue": random.randint(0,360),
                "rating": round(random.uniform(4.2,4.9),1),
                "plat": "Epic", "rel": "2024-01-01", "size": "30 GB",
                "desc": f"{title} is FREE on Epic Games. Claim and keep forever.",
                "img": img, "url": "https://store.epicgames.com/free-games"
            }
            if is_upcoming:
                g["upcoming"] = True
                g["startHrs"] = 30
                g["hrs"] = 198
            else:
                g["today"] = "free"
                g["hrs"] = 30
            games.append(g)
            idx += 1
    except Exception as e:
        print("Epic fail:", e)
    return games

def fetch_steam_free():
    # Steam eke free games - hamadama free games 4k
    return [
        {"id": 300, "title": "Counter-Strike 2", "genre": "Shooter", "sale": 0, "normal": 4990, "hue": 30, "rating": 4.7, "plat": "Steam", "today": "f2p", "hrs": 96, "rel": "2023-09-27", "size": "40 GB", "desc": "Free to play tactical shooter. Most played game on Steam.", "img": "", "url": "https://store.steampowered.com/app/730/"},
        {"id": 301, "title": "Dota 2", "genre": "Action", "sale": 0, "normal": 3990, "hue": 200, "rating": 4.6, "plat": "Steam", "today": "f2p", "hrs": 96, "rel": "2013-07-09", "size": "30 GB", "desc": "Free to play MOBA. Play with friends.", "img": "", "url": "https://store.steampowered.com/app/570/"},
        {"id": 302, "title": "Apex Legends", "genre": "Shooter", "sale": 0, "normal": 5990, "hue": 340, "rating": 4.5, "plat": "Steam", "today": "f2p", "hrs": 96, "rel": "2020-11-04", "size": "50 GB", "desc": "Free battle royale hero shooter.", "img": "", "url": "https://store.steampowered.com/app/1172470/"},
        {"id": 303, "title": "Warframe", "genre": "Action", "sale": 0, "normal": 4990, "hue": 250, "rating": 4.7, "plat": "Steam", "today": "f2p", "hrs": 96, "rel": "2013-03-25", "size": "35 GB", "desc": "Free co-op action game.", "img": "", "url": "https://store.steampowered.com/app/230410/"},
    ]

def fetch_news():
    news = []
    try:
        req = urllib.request.Request("https://www.pcgamer.com/feed/", headers={"User-Agent":"Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            text = r.read().decode('utf-8','ignore')
        titles = re.findall(r"<title>(.*?)</title>", text)[1:7]
        links = re.findall(r"<link>(.*?)</link>", text)[1:7]
        for i, t in enumerate(titles):
            t = re.sub(r"<.*?>","",t).strip()
            if not t: continue
            news.append({"id": 400+i, "cat": "NEWS", "col": "#b8f01c", "days": i, "title": t[:90], "sum": "Latest PC gaming news.", "body": [f"{t} - Read full story.", "Check Deals page for best prices."], "src": "PC Gamer", "url": links[i] if i < len(links) else "https://www.pcgamer.com/", "g": {"id": 41, "genre": "Action", "hue": random.randint(0,360)}})
    except Exception as e:
        print("News fail:", e)
    return news

def main():
    rate = get_rate()
    deals = fetch_cheapshark_deals()
    epic_free = fetch_epic_free()
    steam_free = fetch_steam_free()
    news = fetch_news()
    if not deals:
        deals = [{"id":1,"title":"Crown of Ash","genre":"RPG","sale":8990,"normal":11990,"hue":25,"rating":4.7,"plat":"Steam","rel":"2025-09-04","size":"60 GB","desc":"A 70-hour RPG saga."}]
    games = epic_free + steam_free + deals
    out = {"games": games, "news": news, "rate": rate, "updated": datetime.now(timezone.utc).isoformat()}
    with open("data.json","w",encoding="utf-8") as f:
        json.dump(out,f,ensure_ascii=False,indent=2)
    print(f"Done: {len(games)} games ({len(epic_free)} epic, {len(steam_free)} steam free, {len(deals)} deals), {len(news)} news")

if __name__=="__main__":
    main()
