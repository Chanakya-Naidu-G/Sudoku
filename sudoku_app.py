import streamlit as st
import random
import copy

def pattern(r, c):
    return (3 * (r % 3) + r // 3 + c) % 9

def shuffle(s):
    return random.sample(s, len(s))

def generate_sudoku():
    rBase = range(3)
    rows = [g * 3 + r for g in shuffle(rBase) for r in shuffle(rBase)]
    cols = [g * 3 + c for g in shuffle(rBase) for c in shuffle(rBase)]
    nums = shuffle(range(1, 10))
    board = [[nums[pattern(r, c)] for c in cols] for r in rows]
    return board

def remove_cells(board, difficulty):
    puzzle = copy.deepcopy(board)
    empties = {"Easy": 35, "Medium": 45, "Hard": 55}[difficulty]
    while empties > 0:
        i, j = random.randint(0, 8), random.randint(0, 8)
        if puzzle[i][j] != 0:
            puzzle[i][j] = 0
            empties -= 1
    return puzzle

st.set_page_config(page_title="Sudoku", layout="wide")

st.markdown("""
<style>
body {
    background-color: #0b0f19;
}
.sudoku-container {
    display: flex;
    justify-content: center;
    margin-top: 20px;
    gap: 80px;
}
.sudoku-table {
    border-collapse: collapse;
    margin: auto;
}
.sudoku-table td {
    border: 1px solid #444;
    width: 50px;
    height: 50px;
    text-align: center;
    background-color: #1c1f2b;
}
.sudoku-table input {
    width: 48px;
    height: 48px;
    background-color: #1c1f2b;
    border: none;
    text-align: center;
    font-size: 20px;
    color: white;
}
.sudoku-table input:disabled {
    color: #bbb;
    background-color: #2a2d3a;
}
.hint-cell input:disabled {
    background-color: #ffdf00 !important;
    color: black !important;
    font-weight: bold;
}
.block-border {
    border-right: 3px solid #777 !important;
}
.block-bottom {
    border-bottom: 3px solid #777 !important;
}
.answer-table {
    border-collapse: collapse;
    margin: auto;
    opacity: 0.9;
}
.answer-table td {
    border: 1px solid #555;
    width: 35px;
    height: 35px;
    text-align: center;
    background-color: #22283a;
    color: #00ffb3;
    font-size: 16px;
}
.answer-block-border {
    border-right: 2px solid #999 !important;
}
.answer-block-bottom {
    border-bottom: 2px solid #999 !important;
}
</style>
""", unsafe_allow_html=True)

st.sidebar.title("🎮 Sudoku")

difficulty = st.sidebar.radio("Select Difficulty:", ["Easy", "Medium", "Hard"])

for key, default in {
    "puzzle": None,
    "solution": None,
    "hint_count": 0,
    "show_answer_mode": False,
    "hint_positions": []
}.items():
    if key not in st.session_state:
        st.session_state[key] = default

if st.session_state.puzzle is None:
    if st.sidebar.button("New Game"):
        board = generate_sudoku()
        puzzle = remove_cells(board, difficulty)
        st.session_state.solution = copy.deepcopy(board)
        st.session_state.puzzle = copy.deepcopy(puzzle)
        st.session_state.hint_count = 0
        st.session_state.show_answer_mode = False
        st.session_state.hint_positions = []

if st.session_state.puzzle:
    if st.sidebar.button("Show Answer"):
        st.session_state.show_answer_mode = True

    if st.sidebar.button("Hint (Max 3)"):
        if st.session_state.show_answer_mode:
            st.sidebar.info("🟢 You are already viewing the full solution.")
        elif st.session_state.hint_count >= 3:
            st.sidebar.warning("⚠️ You've used all 3 hints!")
        else:
            empty_cells = [
                (i, j)
                for i in range(9)
                for j in range(9)
                if st.session_state.puzzle[i][j] == 0
            ]
            if empty_cells:
                i, j = random.choice(empty_cells)
                st.session_state.puzzle[i][j] = st.session_state.solution[i][j]
                st.session_state.hint_positions.append((i, j))
                st.session_state.hint_count += 1
                st.sidebar.success(f"💡 Hint {st.session_state.hint_count}/3 used!")
            else:
                st.sidebar.info("✅ No empty cells left!")

    if st.sidebar.button("Quit Game"):
        for key in ["puzzle", "solution", "hint_count", "show_answer_mode", "hint_positions"]:
            if key in st.session_state:
                del st.session_state[key]
        st.rerun()

st.title("🧩 Sudoku Puzzle")

if st.session_state.puzzle is not None:
    html = '<div class="sudoku-container">'
    html += '<table class="sudoku-table">'
    for i in range(9):
        html += "<tr>"
        for j in range(9):
            cell_value = st.session_state.puzzle[i][j]
            cell_class = ""
            if j in [2, 5]:
                cell_class += " block-border"
            if i in [2, 5]:
                cell_class += " block-bottom"
            if (i, j) in st.session_state.hint_positions:
                cell_class += " hint-cell"
            if cell_value == 0:
                html += f'<td class="{cell_class}"><input maxlength="1" /></td>'
            else:
                html += f'<td class="{cell_class}"><input value="{cell_value}" disabled /></td>'
        html += "</tr>"
    html += "</table>"

    if st.session_state.show_answer_mode:
        html += '<table class="answer-table">'
        for i in range(9):
            html += "<tr>"
            for j in range(9):
                val = st.session_state.solution[i][j]
                cell_class = ""
                if j in [2, 5]:
                    cell_class += " answer-block-border"
                if i in [2, 5]:
                    cell_class += " answer-block-bottom"
                html += f'<td class="{cell_class}">{val}</td>'
            html += "</tr>"
        html += "</table>"

    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)

    st.markdown(
        f"<p style='text-align:center; color:#ccc;'>💡 Hints used: {st.session_state.hint_count}/3</p>",
        unsafe_allow_html=True
    )
else:
    st.info("Click **New Game** from the sidebar to start playing!")
