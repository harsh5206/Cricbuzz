import streamlit as st
import pandas as pd
import sqlite3
from contextlib import contextmanager
import os

# Context manager for DB connection
@contextmanager
def get_connection():
    os.makedirs('notebooks', exist_ok=True)
    conn = sqlite3.connect('notebooks/cricket.db')
    try:
        yield conn
    finally:
        conn.close()

st.title("⭐ Top Player Stats")

stat_type = st.selectbox("Choose Stat Type", ["Top Run Scorers", "Top Wicket Takers"])

if stat_type == "Top Run Scorers":
    query = """
        SELECT Player AS full_name, Team AS country, Runs AS runs, Avg AS batting_average
        FROM batting_stats
        ORDER BY Runs DESC
        LIMIT 10
    """
else:
    query = """
        SELECT Player AS full_name, Team AS country, Wkts AS wickets, Avg AS bowling_average
        FROM bowling_stats
        ORDER BY Wkts DESC
        LIMIT 10
    """

try:
    with get_connection() as conn:
        df = pd.read_sql(query, conn)
        st.dataframe(df)
except Exception as e:
    st.error(f"⚠️ Error: {e}")
