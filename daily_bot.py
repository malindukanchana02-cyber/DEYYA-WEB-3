import requests, json, datetime, os, feedparser

def get_free_games():
    games = []
    try:
        url = "https://store-site-backend-static-ipv4.ak.epicgames.com/freeGamesPromotions?locale=en-US&country=US&allowCountries=US"
        data = requests.get(url, timeout=15).json()
        for g in data['data']['Catalog']['searchStore']['elements']:
            price = g.get('price', {}).get('totalPrice', {}).get('discountPrice', 999)
            if price != 0:
                continue
            img = ""
            for im in g.get('keyImages', []):
                if im['type'] == 'Thumbnail':
                    img = im['url']
            end = ""
            try:
                promos = g.get('promotions', {}).get('promotionalOffers', [])
                if promos and promos[0]['promotionalOffers']:
                    end = promos[0]['promotionalOffers'][0]['endDate'][:10]
            except:
                pass
            games.append({"title": g.get('title'), "store": "EPIC", "price": "Free", "image": img, "end": end})
    except Exception as e:
        print("Epic Error:", e)

    try:
        url = "https://www.cheapshark.com/api/1.0/deals?storeID=1&upperPrice=0&pageSize=10"
        data = requests.get(url, timeout=15).json()
        for d in data:
            games.append({"title": d['title'], "store": "STEAM", "price": "Free", "image": d['thumb'], "end": "Always Free"})
    except Exception as e:
        print("Steam Error:", e)
    return games

def get_news():
    news = []
    feeds = [
        ("IGN", "https://feeds.ign.com/ign/games-all"),
        ("PC GAMER", "https://www.pcgamer.com/rss/"),
        ("ROCK PAPER SHOTGUN", "https://www.rockpapershotgun.com/feed"),
        ("EUROGAMER", "https://www.eurogamer.net/feed"),
        ("KOTAKU", "https://kotaku.com/rss"),
    ]
    for source, feed_url in feeds:
        try:
            feed = feedparser.parse(feed_url)
            for entry in feed.entries[:6]:
                img = ""
                if 'media_thumbnail' in entry and entry.media_thumbnail:
                    img = entry.media_thumbnail[0]['url']
                news.append({"source": source, "title": entry.title, "desc": entry.get('summary', '')[:150], "link": entry.link, "image": img, "date": entry.get('published', '')[:16]})
        except Exception as e:
            print(source, "Error:", e)
    news.sort(key=lambda x: x.get('date', ''), reverse=True)
    return news[:30]

def get_deals():
    deals = []
    try:
        url = "https://www.cheapshark.com/api/1.0/deals?storeID=1&upperPrice=20&sortBy=Savings&desc=0&pageSize=12"
        data = requests.get(url, timeout=15).json()
        for d in data:
            lkr = int(float(d['salePrice']) * 300)
            old_lkr = int(float(d['normalPrice']) * 300)
            deals.append({"title": d['title'], "store": "STEAM", "price": f"Rs. {lkr:,}", "oldPrice": f"Rs. {old_lkr:,}", "image": d['thumb'], "discount": f"-{round(float(d['savings']))}%", "steamID": d['steamAppID']})
    except Exception as e:
        print("Deals Error:", e)
    return deals

def get_keys_count():
    if not os.path.exists('keys.txt'):
        open('keys.txt', 'w').write("")
    with open('keys.txt') as f:
        return len([k for k in f.readlines() if k.strip()])

def deliver_key(game, customer_wa, method):
    with open('keys.txt') as f:
        keys = [k.strip() for k in f.readlines() if k.strip()]
    if not keys:
        return None
    key = keys[0]
    with open('keys.txt', 'w') as f:
        f.write('\n'.join(keys[1:]))
    order = {"time": str(datetime.datetime.now()), "game": game, "customer": customer_wa, "method": method, "key": key, "status": "DELIVERED"}
    orders = []
    if os.path.exists('orders.json'):
        try:
            orders = json.load(open('orders.json'))
        except:
            orders = []
    orders.append(order)
    json.dump(orders, open('orders.json', 'w'), indent=2)
    return key

free_games = get_free_games()
news = get_news()
deals = get_deals()
keys_left = get_keys_count()

final = {
    "updated": str(datetime.datetime.now()),
    "date": str(datetime.date.today()),
    "freeGames": free_games,
    "news": news,
    "deals": deals,
    "keys_left": keys_left
}

with open('games.json', 'w', encoding='utf-8') as f:
    json.dump(final, f, indent=2, ensure_ascii=False)

print(f"DONE - Free: {len(free_games)} | News: {len(news)} | Deals: {len(deals)} | Keys: {keys_left}")
