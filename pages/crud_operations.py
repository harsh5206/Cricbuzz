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

st.title("🛠️ CRUD Operations for Batting & Bowling Stats")

data_type = st.selectbox("Select Data Type", ["Batting Stats", "Bowling Stats"])
action = st.selectbox("Choose Action", ["Create", "Read", "Update", "Delete"])

# Dropdown options
type_options = ["IPL", "T20", "ODI", "Test"]
team_options = ["India", "Australia", "England", "South Africa", "New Zealand", "Pakistan", "Sri Lanka", "West Indies", "Bangladesh", "Afghanistan"]

# -------------------- Create --------------------
if action == "Create":
    if data_type == "Batting Stats":
        player = st.text_input("Player Name")
        team = st.selectbox("Team", team_options)
        type_ = st.selectbox("Type", type_options)
        m = st.number_input("Matches Played", min_value=0, step=1)
        inn = st.number_input("Innings", min_value=0, step=1)
        no = st.number_input("Not Outs", min_value=0, step=1)
        runs = st.number_input("Runs Scored", min_value=0, step=1)
        hs = st.number_input("Highest Score", min_value=0, step=1)
        avg = st.number_input("Average", min_value=0.0, step=0.01)
        bf = st.number_input("Balls Faced", min_value=0, step=1)
        sr = st.number_input("Strike Rate", min_value=0.0, step=0.01)
        fours = st.number_input("Fours", min_value=0, step=1)
        sixes = st.number_input("Sixes", min_value=0, step=1)
        fifties = st.number_input("50s", min_value=0, step=1)
        hundreds = st.number_input("100s", min_value=0, step=1)
        double_hundreds = st.number_input("200s", min_value=0, step=1)

        if st.button("Add Batting Stats"):
            query = """
                INSERT INTO batting_stats (Player, Team, Type, M, Inn, NO, Runs, HS, Avg, BF, SR, "4s", "6s", "50", "100", "200")
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """
            values = (player, team, type_, m, inn, no, runs, hs, avg, bf, sr, fours, sixes, fifties, hundreds, double_hundreds)
            with get_connection() as conn:
                cur = conn.cursor()
                cur.execute(query, values)
                conn.commit()
                st.success("✅ Batting stats added successfully!")
                st.experimental_rerun = None

    else:  # Bowling Stats
        player = st.text_input("Player Name")
        team = st.selectbox("Team", team_options)
        type_ = st.selectbox("Type", type_options)
        m = st.number_input("Matches Played", min_value=0, step=1)
        inn = st.number_input("Innings", min_value=0, step=1)
        b = st.number_input("Balls Bowled", min_value=0, step=1)
        runs = st.number_input("Runs Given", min_value=0, step=1)
        wkts = st.number_input("Wickets Taken", min_value=0, step=1)
        bbi = st.text_input("Best Bowling Innings (BBI)")
        bbm = st.text_input("Best Bowling Match (BBM)")
        econ = st.number_input("Economy", min_value=0.0, step=0.01)
        avg = st.number_input("Bowling Average", min_value=0.0, step=0.01)
        sr = st.number_input("Strike Rate", min_value=0.0, step=0.01)
        five_w = st.number_input("5W (5 wickets in innings)", min_value=0, step=1)
        ten_w = st.number_input("10W (10 wickets in match)", min_value=0, step=1)

        if st.button("Add Bowling Stats"):
            query = """
                INSERT INTO bowling_stats (Player, Team, Type, M, Inn, B, Runs, Wkts, BBI, BBM, Econ, Avg, SR, "5W", "10W")
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """
            values = (player, team, type_, m, inn, b, runs, wkts, bbi, bbm, econ, avg, sr, five_w, ten_w)
            with get_connection() as conn:
                cur = conn.cursor()
                cur.execute(query, values)
                conn.commit()
                st.success("✅ Bowling stats added successfully!")
                st.experimental_rerun = None

# -------------------- Read --------------------
elif action == "Read":
    table = "batting_stats" if data_type == "Batting Stats" else "bowling_stats"
    with get_connection() as conn:
        df = pd.read_sql(f"SELECT * FROM {table}", conn)
        st.dataframe(df)

# -------------------- Update --------------------
elif action == "Update":
    player_name = st.text_input("Player Name to Update")
    if data_type == "Batting Stats":
        new_runs = st.number_input("New Runs Scored", min_value=0, step=1)
        if st.button("Update Batting Runs"):
            query = "UPDATE batting_stats SET Runs = ? WHERE Player = ?"
            with get_connection() as conn:
                cur = conn.cursor()
                cur.execute(query, (new_runs, player_name))
                conn.commit()
                st.success("✅ Batting stats updated successfully!")
                st.experimental_rerun = None

    else:  # Bowling Stats
        new_wkts = st.number_input("New Wickets Taken", min_value=0, step=1)
        if st.button("Update Bowling Wickets"):
            query = "UPDATE bowling_stats SET Wkts = ? WHERE Player = ?"
            with get_connection() as conn:
                cur = conn.cursor()
                cur.execute(query, (new_wkts, player_name))
                conn.commit()
                st.success("✅ Bowling stats updated successfully!")
                st.experimental_rerun = None

# -------------------- Delete --------------------
elif action == "Delete":
    player_name = st.text_input("Player Name to Delete")
    table = "batting_stats" if data_type == "Batting Stats" else "bowling_stats"

    if st.button("Delete Player Stats"):
        query = f"DELETE FROM {table} WHERE Player = ?"
        with get_connection() as conn:
            cur = conn.cursor()
            cur.execute(query, (player_name,))
            conn.commit()
            st.success("✅ Player stats deleted successfully!")
            st.experimental_rerun = None
