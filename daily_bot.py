import json
from datetime import datetime, timezone

# DEYYA - Simple Bot - Always Works
games = [
  {"id": 200, "title": "Counter-Strike 2", "genre": "Shooter", "sale": 0, "normal": 4990, "hue": 30, "rating": 4.7, "plat": "Steam", "today": "f2p", "hrs": 96, "rel": "2023-09-27", "size": "40 GB", "desc": "Free to play tactical shooter.", "img": "", "url": "https://store.steampowered.com/app/730/"},
  {"id": 201, "title": "Dota 2", "genre": "Action", "sale": 0, "normal": 3990, "hue": 200, "rating": 4.6, "plat": "Steam", "today": "f2p", "hrs": 96, "rel": "2013-07-09", "size": "30 GB", "desc": "Free MOBA game.", "img": "", "url": "https://store.steampowered.com/app/570/"},
  {"id": 202, "title": "Apex Legends", "genre": "Shooter", "sale": 0, "normal": 5990, "hue": 340, "rating": 4.5, "plat": "Steam", "today": "f2p", "hrs": 96, "rel": "2020-11-04", "size": "50 GB", "desc": "Free battle royale.", "img": "", "url": "https://store.steampowered.com/app/1172470/"},
  {"id": 203, "title": "Warframe", "genre": "Action", "sale": 0, "normal": 4990, "hue": 250, "rating": 4.7, "plat": "Steam", "today": "f2p", "hrs": 96, "rel": "2013-03-25", "size": "35 GB", "desc": "Free co-op action.", "img": "", "url": "https://store.steampowered.com/app/230410/"},
  {"id": 204, "title": "PUBG: Battlegrounds", "genre": "Shooter", "sale": 0, "normal": 4990, "hue": 20, "rating": 4.4, "plat": "Steam", "today": "f2p", "hrs": 96, "rel": "2017-12-20", "size": "40 GB", "desc": "Free battle royale.", "img": "", "url": "https://store.steampowered.com/app/578080/"},
  {"id": 205, "title": "Team Fortress 2", "genre": "Shooter", "sale": 0, "normal": 2990, "hue": 40, "rating": 4.8, "plat": "Steam", "today": "f2p", "hrs": 96, "rel": "2007-10-10", "size": "20 GB", "desc": "Free team shooter.", "img": "", "url": "https://store.steampowered.com/app/440/"},
  {"id": 101, "title": "Crown of Ash", "genre": "RPG", "sale": 8990, "normal": 11990, "hue": 25, "rating": 4.7, "plat": "Steam", "rel": "2025-09-04", "size": "60 GB", "desc": "70-hour RPG saga.", "img": "", "url": "https://store.steampowered.com/"},
  {"id": 102, "title": "Hollow Parish", "genre": "Horror", "sale": 3990, "normal": 5990, "hue": 140, "rating": 4.6, "plat": "Steam", "rel": "2024-10-31", "size": "22 GB", "desc": "Horror adventure.", "img": "", "url": "https://store.steampowered.com/"},
  {"id": 103, "title": "Apex Circuit GT", "genre": "Racing", "sale": 7990, "normal": 9990, "hue": 340, "rating": 4.5, "plat": "Steam", "rel": "2025-07-11", "size": "50 GB", "desc": "Circuit racing.", "img": "", "url": "https://store.steampowered.com/"},
  {"id": 104, "title": "Lantern Grove", "genre": "Indie", "sale": 1490, "normal": 2490, "hue": 45, "rating": 4.8, "plat": "Steam", "rel": "2024-08-02", "size": "2 GB", "desc": "Cosy puzzle adventure.", "img": "", "url": "https://store.steampowered.com/"},
  {"id": 105, "title": "Wilds of Kael", "genre": "Adventure", "sale": 5990, "normal": 9990, "hue": 170, "rating": 4.6, "plat": "Steam", "rel": "2025-02-14", "size": "38 GB", "desc": "Story-driven journey.", "img": "", "url": "https://store.steampowered.com/"},
  {"id": 106, "title": "Ember Throne", "genre": "RPG", "sale": 10990, "normal": 15990, "hue": 8, "rating": 4.7, "plat": "Steam", "rel": "2026-02-06", "size": "65 GB", "desc": "Fantasy RPG.", "img": "", "url": "https://store.steampowered.com/"},
]

news = [
  {"id": 400, "cat": "NEWS", "col": "#b8f01c", "days": 0, "title": "Free games this week on Steam and Epic", "sum": "Claim these free games before they expire.", "body": ["Check Free Games section for this week's free games."], "src": "DEYYA", "url": "https://store.epicgames.com/free-games", "g": {"id": 41, "genre": "Action", "hue": 100}},
  {"id": 401, "cat": "GUIDE", "col": "#ffb347", "days": 1, "title": "How to claim a free Epic game in under a minute", "sum": "Simple guide for weekly giveaway.", "body": ["Open Epic, sign in, claim free game."], "src": "DEYYA", "url": "https://store.epicgames.com/free-games", "g": {"id": 42, "genre": "Action", "hue": 200}},
]

out = {"games": games, "news": news, "rate": 300, "updated": datetime.now(timezone.utc).isoformat()}
with open("data.json","w",encoding="utf-8") as f:
    json.dump(out,f,ensure_ascii=False,indent=2)
print("Done - Simple bot works!")
