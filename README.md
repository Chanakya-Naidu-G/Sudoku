# 🧩 Sudoku App

A dark-themed, interactive Sudoku game built with [Streamlit](https://streamlit.io/).

## Features

- 🎮 Three difficulty levels: **Easy**, **Medium**, **Hard**
- 💡 Up to **3 hints** per game — reveals a random empty cell
- 📋 **Show Answer** mode to reveal the full solution side-by-side
- 🔄 **New Game** generates a fresh, randomized puzzle every time
- 🚪 **Quit Game** resets the session

## Getting Started

### Prerequisites

- Python 3.8+
- pip

### Installation

```bash
# Clone the repository
git clone https://github.com/your-username/sudoku-app.git
cd sudoku-app

# Install dependencies
pip install -r requirements.txt
```

### Running the App

```bash
streamlit run sudoku_app.py
```

The app will open automatically in your browser at `http://localhost:8501`.

## Dependencies

| Package    | Purpose              |
|------------|----------------------|
| streamlit  | Web app framework    |

Install all dependencies via:

```bash
pip install streamlit
```

Or use a `requirements.txt`:

```
streamlit>=1.30.0
```

## Project Structure

```
sudoku-app/
├── sudoku_app.py   # Main application
├── README.md       # This file
└── .gitignore      # Git ignore rules
```

## How It Works

- Puzzles are generated using a **randomized pattern-based algorithm** that guarantees a valid Sudoku board.
- Cells are removed based on difficulty (35 / 45 / 55 empty cells for Easy / Medium / Hard).
- Game state is managed via Streamlit's `st.session_state`.

## License

MIT
