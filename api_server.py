from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import uvicorn
import threading
import time
from database_manager import IntelligenceDB
from intel_agent import FieldAgent

# --- SETUP ---
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="static"), name="static")


# --- BACKGROUND TASK ---
def background_scanner():
    print(">> AUTONOMOUS SCANNING SYSTEM: ACTIVE")
    while True:
        try:
            agent = FieldAgent()
            agent.gather_intelligence()
            print(">> System entering standby mode... (300 seconds)")
            time.sleep(300)
        except Exception as e:
            print(f"!! Scan Error: {e}")
            time.sleep(60)


# --- ROUTES ---
@app.get("/dashboard", response_class=HTMLResponse)
def serve_dashboard():
    with open("dashboard.html", "r", encoding="utf-8") as f:
        html_content = f.read()
    html_content = html_content.replace("http://127.0.0.1:8000", "")
    return html_content


@app.get("/")
def home():
    return {"Status": "Spectre Server Online", "Access": "Go to /dashboard"}


@app.get("/intel")
def get_intel():
    db = IntelligenceDB()
    data = db.get_all_intel()
    db.close()

    formatted_data = []
    for r in data:
        formatted_data.append({
            "id": r[0],
            "title": r[1],
            "source": r[2],
            "category": r[3],
            "analysis": r[4],
            "timestamp": r[5]
        })
    return formatted_data


@app.get("/intel/critical")
def get_critical():
    db = IntelligenceDB()
    data = db.get_critical_intel()
    db.close()

    formatted_data = []
    for r in data:
        formatted_data.append({
            "id": r[0],
            "title": r[1],
            "source": r[2],
            "category": r[3],
            "analysis": r[4],
            "timestamp": r[5]
        })
    return formatted_data


@app.get("/intel/stats")
def get_stats():
    db = IntelligenceDB()
    data = db.get_stats()
    db.close()
    stats = {row[0]: row[1] for row in data}
    return stats


# --- ENTRY POINT ---
if __name__ == "__main__":
    scanner_thread = threading.Thread(target=background_scanner, daemon=True)
    scanner_thread.start()
    print(">> Spectre Command Center Starting...")
    uvicorn.run(app, host="0.0.0.0", port=8000)