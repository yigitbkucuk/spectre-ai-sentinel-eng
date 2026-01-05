import requests
from bs4 import BeautifulSoup
from database_manager import IntelligenceDB
from ai_analyst import IntelligenceAnalyst  # AI Module Activated


class FieldAgent:
    def __init__(self):
        self.db = IntelligenceDB()
        print(">> [SYSTEM] Initializing AI Analyst (Ollama)...")
        self.analyst = IntelligenceAnalyst()

        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }

    def gather_intelligence(self):
        targets = [
            ("https://thehackernews.com/", "The Hacker News", "h2", "home-title"),
            ("https://techcrunch.com/category/security/", "TechCrunch", "h3", "loop-card__title")
        ]

        print(f">> Agent Started. Scanning Targets...")

        for url, source_name, tag, class_name in targets:
            self.scan_target(url, source_name, tag, class_name)

    def scan_target(self, url, source_name, tag, class_name):
        try:
            print(f">> Connecting to: {source_name}...")
            response = requests.get(url, headers=self.headers, timeout=10)

            if response.status_code == 200:
                soup = BeautifulSoup(response.content, "html.parser")

                if class_name:
                    news_cards = soup.find_all(tag, class_=class_name)
                else:
                    news_cards = soup.find_all(tag)

                # Limit set to 5 for optimal AI processing speed in demo
                for card in news_cards[:5]:
                    headline = card.text.strip()

                    if len(headline) < 10:
                        continue

                    # --- AI ANALYSIS ---
                    ai_report = self.analyst.analyze(headline)

                    self.db.add_intel(headline, source_name, "Cyber Security", ai_report)

            else:
                print(f"!! Error: Could not access {source_name}")

        except Exception as e:
            print(f"!! Critical Error ({source_name}): {e}")


if __name__ == "__main__":
    agent = FieldAgent()
    agent.gather_intelligence()