# ============================
# app.py (Setup)
# ============================
import streamlit as st
from config import SETTINGS

# ----------------------------------------
# Page config
# ----------------------------------------
st.set_page_config(page_title="Savings Monopoly — Setup", layout="centered")
st.title("💰 Savings Monopoly — Setup")

# ----------------------------------------
# Load workshop settings from config.py
# game.py and results.py read these from session_state, so nothing else needs to change.
# ----------------------------------------
st.session_state.facilitator_settings = dict(SETTINGS)

goal        = SETTINGS["goal"]
income      = SETTINGS["income"]
fixed_costs = SETTINGS["fixed_costs"]
rounds      = SETTINGS["rounds"]
ef_cap      = SETTINGS["ef_cap"]

# ----------------------------------------
# Player Creation Form
# ----------------------------------------
st.header("Create Player")

# CORNER CASE: available budget could be 0 or negative
available = max(0, income - fixed_costs)
st.markdown(f"**Available monthly budget:** SAR {available:,}")

if available == 0:
    st.warning("⚠️ No budget available to allocate. Please check config.py.")

with st.form("create_player_form"):
    team = st.text_input("Team Name")
    name = st.text_input("Player Name")
    desc = st.text_input("Savings Goal Description")

    c1, c2, c3 = st.columns(3)
    with c1:
        wants = st.number_input(
            "Wants (SAR)",
            min_value=0, max_value=max(1, available),
            step=50,
            value=min(available // 3, available),
        )
    with c2:
        ef = st.number_input(
            "Emergency Fund (SAR)",
            min_value=0, max_value=max(1, available),
            step=50,
            value=min(available // 3, available),
        )
    with c3:
        # Default savings = whatever is left after wants and ef defaults
        default_savings = max(0, available - (available // 3) - (available // 3))
        savings = st.number_input(
            "Savings Goal (SAR)",
            min_value=0, max_value=max(1, available),
            step=50,
            value=default_savings,
        )

    submitted = st.form_submit_button("Create Player")

    if submitted:
        has_error = False

        if not team.strip():
            st.error("Please enter a team name.")
            has_error = True
        if not name.strip():
            st.error("Please enter a player name.")
            has_error = True
        if not desc.strip():
            st.error("Please enter a savings goal description.")
            has_error = True
        if available == 0:
            st.error("Cannot create a player with zero available budget. Please check config.py.")
            has_error = True
        if wants + ef + savings != available:
            st.error(
                f"Wants + Emergency Fund + Savings must equal the available budget "
                f"(SAR {available:,}). Currently: SAR {wants + ef + savings:,}."
            )
            has_error = True

        if not has_error:
            # Reset all game-related session state so a new game starts clean.
            for key in ["used_card_titles", "life_cards"]:
                if key in st.session_state:
                    del st.session_state[key]

            st.session_state.player = {
                "team":          team.strip(),
                "name":          name.strip(),
                "goal_desc":     desc.strip(),
                "income":        income,
                "fixed_costs":   fixed_costs,
                "allocation":    {"wants": wants, "ef": ef, "savings": savings},
                "rounds_played": 0,
                "savings":       0,
                "ef_balance":    0,
                "ef_cap":        ef_cap,
                "emotion":       5,
                "time":          5,
                "decision_log":  [],
                "current_card":  None,
                "choice_made":   False,
            }

            st.success(f"✅ Player {name.strip()} created! Redirecting to game…")

            try:
                st.switch_page("pages/game.py")
            except Exception as e:
                st.error(
                    f"Could not redirect to the game page automatically. "
                    f"Please navigate there manually. (Error: {e})"
                )

st.markdown("---")
st.caption("Each round your allocated EF and Savings amounts are added before drawing a life card.")