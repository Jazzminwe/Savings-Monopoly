# ============================
# app.py (Setup)
# ============================
from pathlib import Path

import streamlit as st
from config import PROFILES

st.set_page_config(page_title="Savings Monopoly — Setup", layout="centered")
st.title("💰 Savings Monopoly — Setup")


# ----------------------------------------
# Helpers
# ----------------------------------------
def show_avatar(profile, width=140):
    """Show the profile picture, or the emoji avatar if the image file is missing."""
    path = profile.get("image")
    if path and Path(path).exists():
        st.image(path, width=width)
    else:
        st.markdown(
            f"<div style='font-size:4rem; line-height:1.2'>{profile.get('avatar', '👤')}</div>",
            unsafe_allow_html=True,
        )


def select_profile(key):
    st.session_state["profile_key"] = key


# ----------------------------------------
# Step 1: choose a profile
# ----------------------------------------
st.header("1. Choose your profile")

PROFILE_CARD_HEIGHT = 370  # raise this if the text gets cut off (a scrollbar appears)

cols = st.columns(len(PROFILES), gap="medium")
for col, (key, prof) in zip(cols, PROFILES.items()):
    with col:
        is_selected = st.session_state.get("profile_key") == key
        with st.container(border=True, height=PROFILE_CARD_HEIGHT):
            show_avatar(prof)
            st.subheader(f"{prof['name']}, {prof['age']}")
            st.caption(prof["label"])
            st.write(prof["bio"])
            st.markdown(f"**Monthly income:** SAR {prof['settings']['income']:,}")
        st.button(
            "✅ Selected" if is_selected else f"Play as {prof['name']}",
            key=f"pick_{key}",
            type="primary" if is_selected else "secondary",
            use_container_width=True,
            on_click=select_profile,
            args=(key,),
        )

profile_key = st.session_state.get("profile_key")
if profile_key not in PROFILES:
    st.info("👆 Pick a profile to continue.")
    st.stop()

profile  = PROFILES[profile_key]
settings = profile["settings"]

goal        = settings["goal"]
income      = settings["income"]
fixed_costs = settings["fixed_costs"]
rounds      = settings["rounds"]
ef_cap      = settings["ef_cap"]

st.markdown(f"### {profile['name']}'s life context")
for item in profile["context"]:
    st.markdown(f"- {item}")

# ----------------------------------------
# Step 2: create the player
# ----------------------------------------
st.header("2. Create Player")

# CORNER CASE: available budget could be 0 or negative
available = max(0, income - fixed_costs)
st.markdown(
    f"**Monthly income:** SAR {income:,} · **Fixed costs:** SAR {fixed_costs:,} · "
    f"**Available to allocate:** SAR {available:,}"
)
st.markdown(f"**Savings goal:** SAR {goal:,} within {rounds} months")

if available == 0:
    st.warning("⚠️ No budget available to allocate. Please check config.py.")

with st.form("create_player_form"):
    team = st.text_input("Team Name")
    name = st.text_input("Player Name")
    desc = st.text_input("Savings Goal Description")

    c1, c2, c3 = st.columns(3)
    with c1:
        wants = st.number_input(
            "Wants (SAR / month)",
            min_value=0, max_value=max(1, available),
            step=50,
            value=min(available // 3, available),
            key=f"wants_{profile_key}",
        )
    with c2:
        ef = st.number_input(
            "Emergency Fund (SAR / month)",
            min_value=0, max_value=max(1, available),
            step=50,
            value=min(available // 3, available),
            key=f"ef_{profile_key}",
        )
    with c3:
        # Default savings = whatever is left after wants and ef defaults
        default_savings = max(0, available - (available // 3) - (available // 3))
        savings = st.number_input(
            "Savings (SAR / month)",
            min_value=0, max_value=max(1, available),
            step=50,
            value=default_savings,
            key=f"sav_{profile_key}",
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
            for key in ["used_card_titles", "life_cards",
                        "alloc_sav", "alloc_ef", "alloc_w", "decision_choice"]:
                if key in st.session_state:
                    del st.session_state[key]

            # game.py and results.py read these settings from session_state
            st.session_state.facilitator_settings = dict(settings)

            st.session_state.player = {
                "profile":       profile_key,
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