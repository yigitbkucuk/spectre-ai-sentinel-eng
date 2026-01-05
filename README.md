# 🕵️‍♂️ PROJECT SPECTRE: AI-Powered Cyber Intelligence Sentinel

**Spectre** is an autonomous intelligence platform that monitors global cybersecurity news feeds, analyzes threats using a **Local Large Language Model (LLM)**, and visualizes actionable intel on a real-time command dashboard.

![Project Status](https://img.shields.io/badge/Status-Active-brightgreen)
![Python](https://img.shields.io/badge/Python-3.10-blue)
![AI Model](https://img.shields.io/badge/AI-Ollama%20%2F%20Llama3-orange)

## 🚀 Mission Brief
In the era of information overload, manual threat monitoring is obsolete. Spectre automates the "Collect > Analyze > Report" cycle. It deploys field agents to scrape cyber news, uses an AI Analyst (Llama3) to generate summary reports and threat levels, and presents everything in a MI6-style interface.

## ⚡ Key Features

* **🕵️ Autonomous Field Agent:** Scrapes live data from sources like *The Hacker News* and *TechCrunch Security*.
* **🧠 Neural Analysis:** Utilizes **Ollama (Llama3)** to read headlines, generate summaries, and assign threat levels (Low/Medium/High).
* **🗄️ Intel Archive:** Stores structured data in SQLite with duplicate prevention.
* **📊 Live Dashboard:** A "Skyfall" inspired UI built with HTML/CSS/JS that updates in real-time.
* **🔄 Concurrency:** Uses Python threading to perform background scanning while serving the API.

## 🛠️ Tech Stack

* **Core:** Python 3.10
* **API:** FastAPI, Uvicorn
* **AI Engine:** Ollama (running Llama3 locally)
* **Data Gathering:** BeautifulSoup4, Requests
* **Frontend:** JavaScript (Fetch API, Chart.js), CSS3 (Custom Fonts)

## ⚙️ Installation & Usage

1.  **Clone the Repository:**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/spectre-ai-sentinel.git](https://github.com/YOUR_USERNAME/spectre-ai-sentinel.git)
    cd spectre-ai-sentinel
    ```

2.  **Install Dependencies:**
    ```bash
    pip install fastapi uvicorn requests beautifulsoup4 ollama
    ```

3.  **Setup AI Model:**
    * Download [Ollama](https://ollama.com).
    * Pull the model: `ollama run llama3`

4.  **Launch Spectre:**
    ```bash
    python api_server.py
    ```

5.  **Access Dashboard:**
    Open `http://localhost:8000/dashboard` in your browser.


## ⚠️ Disclaimer
This tool is for educational and research purposes only. Data is gathered from public sources.

---
*Developed by Yiğit Buğra Küçük*