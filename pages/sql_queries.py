import streamlit as st
import sqlite3
from contextlib import contextmanager
import pandas as pd
import os

@contextmanager
def get_connection():
    os.makedirs('notebooks', exist_ok=True)
    conn = sqlite3.connect('notebooks/cricket.db')
    try:
        yield conn
    finally:
        conn.close()

st.title("📊 Cricket Stats SQL Query Runner")

st.subheader("Select a Question to Run:")

# -------------------- All Questions --------------------
questions = {
    # Beginner Level
    "Q1. Players representing India":
        "SELECT Player, Team, Type FROM batting_stats WHERE Team='India' UNION SELECT Player, Team, Type FROM bowling_stats WHERE Team='India';",

    "Q2. Last 30 matches (simulated with last 30 rows)":
        "SELECT * FROM batting_stats ORDER BY ROWID DESC LIMIT 30;",

    "Q3. Top 10 ODI run scorers":
        "SELECT Player, Team, Runs, Avg, \"100\" AS Centuries FROM batting_stats WHERE Type='ODI' ORDER BY Runs DESC LIMIT 10;",

    "Q4. Highest individual batting score by format":
        "SELECT Type AS Format, Player, MAX(HS) AS HighestScore FROM batting_stats GROUP BY Type ORDER BY HighestScore DESC;",

    "Q5. Top run scorers per type":
        "SELECT Type, Player, MAX(Runs) AS HighestRuns FROM batting_stats GROUP BY Type ORDER BY HighestRuns DESC;",

    "Q6. Top wicket takers per type":
        "SELECT Type, Player, MAX(Wkts) AS MaxWkts FROM bowling_stats GROUP BY Type ORDER BY MaxWkts DESC;",

    "Q7. Player performance across formats":
        "SELECT Player, SUM(CASE WHEN Type='Test' THEN Runs ELSE 0 END) AS TestRuns, SUM(CASE WHEN Type='ODI' THEN Runs ELSE 0 END) AS ODIRuns, SUM(CASE WHEN Type='T20' THEN Runs ELSE 0 END) AS T20Runs, AVG(Avg) AS OverallAvg FROM batting_stats GROUP BY Player HAVING COUNT(DISTINCT Type)>=2;",

    "Q8. Most economical bowlers (simulate)":
        "SELECT Player, AVG(Econ) AS AvgEcon, SUM(Wkts) AS TotalWickets FROM bowling_stats GROUP BY Player HAVING COUNT(*)>=3 ORDER BY AvgEcon ;",

    "Q9. Matches played by format & avg":
        "SELECT Player, Type AS Format, AVG(Avg) AS BattingAvg FROM batting_stats GROUP BY Player, Type;",

    "Q10. Players with 50+ strike rate":
        "SELECT Player, AVG(SR) AS AvgSR, AVG(Runs) AS AvgRuns FROM batting_stats GROUP BY Player HAVING AVG(SR)>=50 ORDER BY AvgSR DESC;",

    "Q11. Players with high average":
        "SELECT Player, AVG(Avg) AS AvgBatting FROM batting_stats GROUP BY Player ORDER BY AvgBatting DESC;"
}

# -------------------- Dropdown & Run --------------------
selected_question = st.selectbox("Select a Question", list(questions.keys()))

if st.button("Run Query"):
    query = questions[selected_question]
    try:
        with get_connection() as conn:
            df = pd.read_sql(query, conn)
            st.dataframe(df)
    except Exception as e:
        st.error(f"❌ Error running query: {e}")