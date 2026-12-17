import os, json, html
from urllib.parse import urlencode
from urllib.request import urlopen
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="ESP32 Smart Hub")

@app.get("/")
def home():
    return {"server": "ESP32 Smart Hub", "status": "online"}

@app.get("/status")
def status():
    return {"status": "running"}

@app.get("/yt", response_class=HTMLResponse)
def yt(q: str, k: str = ""):
    if k != os.getenv("DEVICE_KEY"):
        return HTMLResponse("Wrong device key", 401)
    params = urlencode({"part": "snippet", "type": "video",
        "maxResults": 5, "q": q, "key": os.getenv("YT_API_KEY", "")})
    try:
        url = "https://www.googleapis.com/youtube/v3/search?" + params
        with urlopen(url, timeout=10) as r:
            items = json.load(r)["items"]
    except Exception:
        return HTMLResponse("YouTube API error", 502)
    out = "<p>YouTube search results from your ESP32 Smart Hub server:</p>"
    for n, v in enumerate(items, 1):
        s = v["snippet"]
        t = html.escape(html.unescape(s["title"]))
        c = html.escape(s["channelTitle"])
        out += f"<p>{n}. {t}<br>Channel: {c}</p>"
    return out
