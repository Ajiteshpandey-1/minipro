import random
import streamlit as st

# Game configuration
snakes = {95: 28, 56: 4}
ladders = {2: 59, 67: 97}

# -----------------------------------------------------------------------------
# 1. Page Configuration & Custom Styling
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Snakes & Ladders AI Game", page_icon="🎲", layout="centered"
)

# Custom CSS for a beautiful, colorful layout
st.markdown(
    """
    <style>
    .big-title { font-size: 42px !important; font-weight: 700; color: #FF4B4B; text-align: center; margin-bottom: 20px; }
    .stat-box { background-color: #f0f2f6; padding: 20px; border-radius: 10px; border-left: 5px solid #FF4B4B; }
    .win-box { background-color: #D4EDDA; padding: 20px; border-radius: 10px; border-left: 5px solid #28A745; color: #155724; text-align: center; }
    </style>
""",
    unsafe_allow_html=True,
)

st.markdown('<div class="big-title">🐍 Snakes & Ladders 🪜</div>', unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 2. Session State Initialization
# -----------------------------------------------------------------------------
if "position" not in st.session_state:
    st.session_state.position = 0
if "logs" not in st.session_state:
    st.session_state.logs = ["Game started! Good luck."]
if "dice_val" not in st.session_state:
    st.session_state.dice_val = 0
if "game_over" not in st.session_state:
    st.session_state.game_over = False


# -----------------------------------------------------------------------------
# 3. Game Logic Functions
# -----------------------------------------------------------------------------
def roll_dice():
    if st.session_state.game_over:
        return

    dice_roll = random.randint(1, 6)
    st.session_state.dice_val = dice_roll
    current_pos = st.session_state.position
    new_pos = current_pos + dice_roll

    # Check boundaries
    if new_pos > 100:
        st.session_state.logs.append(
            f"🎲 Rolled a {dice_roll}. You need an exact {100 - current_pos} to win! (Stayed at {current_pos})"
        )
        return

    log_entry = f"🎲 Rolled a {dice_roll}. Moved from {current_pos} ➡️ {new_pos}."
    st.session_state.position = new_pos

    # Check Snakes
    if new_pos in snakes:
        st.session_state.position = snakes[new_pos]
        log_entry += f" 🐍 Oh no, a snake bit you! Slipped down to {st.session_state.position}!"

    # Check Ladders
    elif new_pos in ladders:
        st.session_state.position = ladders[new_pos]
        log_entry += f" 🪜 Yayyyy! You found a ladder! Climbed up to {st.session_state.position}!"

    # Check Win Condition
    if st.session_state.position == 100:
        st.session_state.game_over = True
        log_entry += " 🏆 YOU WON THE GAME!"

    st.session_state.logs.append(log_entry)


def reset_game():
    st.session_state.position = 0
    st.session_state.logs = ["Game restarted! New journey begins."]
    st.session_state.dice_val = 0
    st.session_state.game_over = False


# -----------------------------------------------------------------------------
# 4. User Interface (UI) Layout
# -----------------------------------------------------------------------------
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Player Dashboard")
    # Clean, modern metrics display
    st.metric(label="Player Name", value="Ajitesh")

    # Dynamic styling depending on whether the game is won
    if st.session_state.game_over:
        st.markdown(
            f'<div class="win-box"><h3>🎉 Congratulations!</h3><p>You reached position {st.session_state.position} and won!</p></div>',
            unsafe_allow_html=True,
        )
        st.balloons()
    else:
        st.markdown(
            f'<div class="stat-box"><h4>Current Position: <b>{st.session_state.position} / 100</b></h4></div>',
            unsafe_allow_html=True,
        )

    st.write("---")

    # Interactive Buttons
    if not st.session_state.game_over:
        if st.button(
            "🎲 Roll Dice", type="primary", use_container_width=True
        ):
            roll_dice()
            st.rerun()
    else:
        st.button(
            "🔄 Play Again",
            type="primary",
            on_click=reset_game,
            use_container_width=True,
        )

    if st.session_state.dice_val > 0 and not st.session_state.game_over:
        st.info(f"You just rolled a: **{st.session_state.dice_val}**")

with col2:
    st.subheader("📜 Live Match Commentary")
    # Displaying logs in reverse order so the newest activity is always on top
    for log in reversed(st.session_state.logs):
        if "🏆" in log:
            st.success(log)
        elif "🐍" in log:
            st.error(log)
        elif "🪜" in log:
            st.warning(log)
        else:
            st.write(log)

# Optional Add-on: Visual Progress Bar
st.write("---")
st.write("**Your Progress to 100:**")
st.progress(st.session_state.position / 100)