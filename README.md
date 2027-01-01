# ♻️ Public Waste Collection Monitoring System (CleanCity Monitor)

A web-based application built using **Python, Streamlit, SQLite, and Folium** that enables citizens to report uncollected garbage with geo-tagged photos and assists municipal authorities in tracking, visualizing, and resolving sanitation complaints.

---

## 👥 Team Details — Eco Innovators (3rd Sem, Data Science)
* **Deepika G** — `1HM25DS007`
* **Kirana Oursang** — `1HM25DS008`
* **Prarthana M** — `1HM25DS012`
* **Thanushree** — `1HM25DS021`

---

## ✨ Key Features
### 1. Citizen Portal
* **Geo-Tagged Reporting:** Submit uncollected garbage reports with ward selection, waste category, GPS coordinates, and photo evidence.
* **Live Status Tracking:** Track submitted complaints in real time (`Pending` → `Assigned to Truck` → `Resolved`).

### 2. Municipal Authority Dashboard
* **KPI Metrics:** Real-time counters for Total, Pending, and Resolved complaints.
* **Interactive Hotspot Map:** Geo-tagged pins plotted on OpenStreetMap (Red = Pending, Green = Resolved).
* **Inspection & Resolution:** View uploaded waste photos and update ticket statuses directly in the SQLite database.

---

## 🛠️ Tech Stack
* **Frontend & Backend:** Python, Streamlit
* **Database:** SQLite (`sqlite3`)
* **Geospatial Mapping:** Folium (`streamlit-folium`)
* **Data & Image Processing:** Pandas, Pillow (`PIL`)

---

## 🚀 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com<your-username>/<your-repo-name>.git
   cd <your-repo-name>
   ```

2. **Install dependencies:**
   ```bash
   python -m pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python -m streamlit run app.py
   ```
