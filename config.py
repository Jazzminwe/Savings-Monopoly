# config.py
# Profiles and their workshop settings, shared by every participant.
# Edit the values, commit and push to GitHub; Streamlit Cloud redeploys automatically.
# NOTE: all numbers and texts below are placeholders to tune after playtesting.

# Every Nth month the player recovers 1 time (a quieter month). Set to 0 to switch off.
TIME_RECOVERY_EVERY = 3

PROFILES = {
    "student": {
        "label": "University Student",
        "name": "Layla",
        "age": 21,
        "avatar": "🎓",                  # shown if the image file is missing
        "image": "assets/student.png",   # optional; falls back to the avatar emoji
        "bio": (
            "Layla is in her third year at university in Riyadh. She lives with her "
            "family, gets a monthly stipend plus an allowance from her parents and "
            "earns a little extra from tutoring."
        ),
        "context": [
            "Income: university stipend, family allowance and occasional tutoring",
            "Main costs: transport, phone, food on campus",
            "Graduation is in two years; a first salary is on the horizon",
            "Saving for: a laptop upgrade and a graduation trip",
        ],
        "settings": {
            "goal": 3500,         # Savings goal (SAR)
            "income": 1500,       # Monthly income (SAR)
            "fixed_costs": 800,   # Fixed monthly costs / needs (SAR)
            "rounds": 10,         # Number of rounds (months)
            "ef_cap": 1500,       # Emergency fund cap (SAR)
        },
    },
    "professional": {
        "label": "Early-Career Professional",
        "name": "Khalid",
        "age": 29,
        "avatar": "💼",
        "image": "assets/professional.png",
        "bio": (
            "Khalid has worked in marketing for five years. He rents an apartment, "
            "supports his parents a little each month and wants to buy a car."
        ),
        "context": [
            "Income: monthly salary",
            "Main costs: rent, car, family support, utilities",
            "Has a stable job but no emergency fund yet",
            "Saving for: a car down payment",
        ],
        "settings": {
            "goal": 20000,
            "income": 9000,
            "fixed_costs": 5500,
            "rounds": 12,
            "ef_cap": 10000,
        },
    },
}