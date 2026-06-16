import streamlit as st

# Winning combinations
wins = [
    [1,2,3],
    [4,5,6],
    [7,8,9],
    [1,4,7],
    [2,5,8],
    [3,6,9],
    [1,5,9],
    [3,5,7]
]

# Initialize board
def init_board():
    return {i: "" for i in range(1, 10)}

# Check winner
def check_winner(board):
    for combo in wins:
        if board[combo[0]] == board[combo[1]] == board[combo[2]] != "":
            return board[combo[0]]
    return None


st.set_page_config(page_title="Tic Tac Toe", page_icon="🎮")

st.title("🎮 Tic Tac Toe Game")
st.markdown("### X vs O - Click to Play")

# ---------------- SESSION STATE ----------------
if "board" not in st.session_state:
    st.session_state.board = init_board()

if "current" not in st.session_state:
    st.session_state.current = "X"

if "winner" not in st.session_state:
    st.session_state.winner = None

board = st.session_state.board


# ---------------- GAME INFO ----------------
st.subheader(f"👉 Turn: {st.session_state.current}")

# ---------------- MOVE FUNCTION ----------------
def make_move(cell):
    if board[cell] == "" and st.session_state.winner is None:
        board[cell] = st.session_state.current

        winner = check_winner(board)
        if winner:
            st.session_state.winner = winner
        else:
            st.session_state.current = "O" if st.session_state.current == "X" else "X"


# ---------------- BOARD UI ----------------
cols = st.columns(3)

for i in range(1, 10):
    col = cols[(i - 1) % 3]

    with col:
        if st.button(board[i] if board[i] != "" else " ", key=i):
            make_move(i)
            st.rerun()


# ---------------- RESULT ----------------
if st.session_state.winner:
    st.success(f"🏆 Winner: {st.session_state.winner}")
    st.balloons()

elif all(board[i] != "" for i in board):
    st.warning("🤝 Match Draw!")


# ---------------- RESET ----------------
if st.button("🔄 Reset Game"):
    st.session_state.board = init_board()
    st.session_state.current = "X"
    st.session_state.winner = None
    st.rerun()