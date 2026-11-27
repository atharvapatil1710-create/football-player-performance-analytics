# Football Player Performance Analytics

A beginner-friendly football analytics dashboard built with Python, Pandas, Streamlit and Plotly.

## Features
- Filter by season, team, position and player
- Overview KPIs for players, goals, assists and average rating
- Top goal scorers and assist providers
- Player performance table and goals-versus-assists chart
- Team comparison charts
- Position-wise performance and player distribution
- Download filtered data as CSV

## Dataset
`football_players.csv` is a synthetic sample dataset created for demonstration and learning. It does not represent official player or match statistics. Replace it with a properly sourced dataset before making real-world performance claims.

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the dashboard:

   ```bash
   streamlit run app.py
   ```

5. Open the local URL shown in the terminal (usually `http://localhost:8501`).

## Project structure
```text
football-player-performance-analytics/
├── app.py
├── football_players.csv
├── requirements.txt
└── README.md
```
