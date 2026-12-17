from fastapi import FastAPI

app = FastAPI(title="ESP32 Smart Hub")

@app.get("/")
def home():
    return {
        "server": "ESP32 Smart Hub",
        "status": "online"
    }

@app.get("/status")
def status():
    return {"status": "running"}
