import streamlit as st
import numpy as np

# Page configuration
st.set_page_config(
    page_title="Tic Tac Toe",
    page_icon="🎮",
    layout="centered"
)

# CSS Styling
st.markdown("""
<style>
.stApp {
    background-color: #1e1e2f;
    color: white;
}

h1 {
    text-align: center;
    color: #00ff99;
}

h3 {
    text-align: center;
    color: white;
}

.stButton button {
    width: 100%;
    height: 85px;
    font-size: 35px;
    font-weight: bold;
    background-color: #292943;
    color: #00ff99;
    border: 2px solid #00ff99;
    border-radius: 12px;
}

.stButton button:hover {
    background-color: #00ff99;
    color: black;
}
</style>
""", unsafe_allow_html=True)


# Initialize game
if "board" not in st.session_state:
    st.session_state.board = np.zeros((3, 3), dtype=int)

if "current" not in st.session_state:
    st.session_state.current = 1

if "winner" not in st.session_state:
    st.session_state.winner = None

if "scores" not in st.session_state:
    st.session_state.scores = {"X": 0, "O": 0}


# Check winner
def check_winner(b):

    if 3 in np.sum(b, axis=1) or 3 in np.sum(b, axis=0):
        return "X"

    if -3 in np.sum(b, axis=1) or -3 in np.sum(b, axis=0):
        return "O"

    if np.trace(b) == 3 or np.trace(np.fliplr(b)) == 3:
        return "X"

    if np.trace(b) == -3 or np.trace(np.fliplr(b)) == -3:
        return "O"

    if not np.any(b == 0):
        return "DRAW"

    return None


# Restart game
def restart_game():
    st.session_state.board = np.zeros((3, 3), dtype=int)
    st.session_state.current = 1
    st.session_state.winner = None


# Main heading
st.markdown(
    "<h1>🎮 TIC TAC TOE</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<h3>Challenge your friend and win the game!</h3>",
    unsafe_allow_html=True
)

st.write("")

# Scoreboard
col1, col2 = st.columns(2)

with col1:
    st.metric("❌ Player X", st.session_state.scores["X"])

with col2:
    st.metric("⭕ Player O", st.session_state.scores["O"])

st.write("---")


# Current player
if st.session_state.winner is None:

    player = "X" if st.session_state.current == 1 else "O"

    st.markdown(
        f"<h3>Current Turn: {player}</h3>",
        unsafe_allow_html=True
    )


# Game board
symbols = {
    0: " ",
    1: "❌",
    -1: "⭕"
}

for r in range(3):

    cols = st.columns(3)

    for c in range(3):

        with cols[c]:

            value = int(st.session_state.board[r, c])

            # Corrected Boolean condition
            is_disabled = bool(
                value != 0 or
                st.session_state.winner is not None
            )

            if st.button(
                symbols[value],
                key=f"{r}_{c}",
                disabled=is_disabled,
                use_container_width=True
            ):

                st.session_state.board[r, c] = st.session_state.current

                result = check_winner(st.session_state.board)

                if result is not None:

                    st.session_state.winner = result

                    if result in ["X", "O"]:
                        st.session_state.scores[result] += 1

                else:
                    st.session_state.current *= -1

                st.rerun()


# Winner message
if st.session_state.winner == "X":

    st.success("🎉 Congratulations! Player X Wins!")

elif st.session_state.winner == "O":

    st.success("🎉 Congratulations! Player O Wins!")

elif st.session_state.winner == "DRAW":

    st.warning("🤝 Oops! It's a Draw!")


st.write("")


# Restart button
if st.button(
    "🔄 RESTART GAME",
    use_container_width=True
):

    restart_game()
    st.rerun()


# Footer
st.markdown(
    "<h3>Made with ❤️ using Python, NumPy & Streamlit</h3>",
    unsafe_allow_html=True
)