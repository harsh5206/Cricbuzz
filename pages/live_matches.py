import streamlit as st
import requests

st.title("📡 Live Matches")

url = "https://cricbuzz-cricket.p.rapidapi.com/matches/v1/live"
headers = {
    "x-rapidapi-host": "cricbuzz-cricket.p.rapidapi.com",
    "x-rapidapi-key": "69050020e8msha69b81542a267b6p1e272ajsn86509330a72c"  # 🔑 replace with your key
}

# Map match types
MATCH_TYPES = {
    "International": 0,
    "League": 1,
    "Domestic": 2,
    "Women": 3
}

try:
    response = requests.get(url, headers=headers, timeout=10)
    if response.status_code == 200:
        data = response.json()
        type_matches = data.get("typeMatches", [])

        if type_matches:
            for match_type in type_matches:
                match_type_name = match_type.get("matchType", "Other")

                # Show readable headers
                st.header(f"🏆 {match_type_name} Matches")

                series = match_type.get("seriesMatches", [])
                if not series:
                    st.info(f"No matches found in {match_type_name}.")
                    continue

                for s in series:
                    matches = s.get("seriesAdWrapper", {}).get("matches", [])
                    for m in matches:
                        match_info = m.get("matchInfo", {})
                        st.subheader(match_info.get("matchDesc", "Match"))
                        st.write(
                            f"**Teams:** {match_info.get('team1', {}).get('teamName')} vs {match_info.get('team2', {}).get('teamName')}")
                        st.write(f"**Status:** {match_info.get('status')}")
                        st.write(
                            f"**Venue:** {match_info.get('venueInfo', {}).get('ground')}, {match_info.get('venueInfo', {}).get('city')}")
                        st.markdown("---")
        else:
            st.info("⚠️ No live matches right now.")
    else:
        st.error(f"❌ API Error: {response.status_code}")

except Exception as e:
    st.error(f"⚠️ Error: {e}")
