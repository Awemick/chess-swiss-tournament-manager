 ♟️ Swiss Chess Tournament Manager

A simple desktop-ready tournament pairing system built with Python and Flask using the Swiss pairing method. Designed to manage multiple rounds, track scores, and compute tie-breaks (like Buchholz).

---

 🔧 Features

- Add players
- Automatically generate Swiss-style pairings
- Track match results per round
- Calculate standings with Buchholz tiebreaks
- Automatically handles odd player counts (assigns BYEs)
- Web interface packaged as a standalone `.exe` (no Python needed)

---

 🚀 How to Run the App

✅ Option 2: Run Standalone Executable (No Python Required)
If you received a pre-built run.exe file:

Double-click the run.exe file (found inside the dist/ folder).

Your default browser will open automatically.

Use the app at:

cpp
Copy
Edit
http://127.0.0.1:5000
❗Note: If it doesn't open, open your browser manually and enter that address.


 ✅ Option 1: If you're using Python

1. Clone the repository or download the source files.
2. Install dependencies:

```bash
pip install flask
Run the app:

bash
Copy
Edit
python run.py
Open a browser and go to:

cpp
Copy
Edit
http://127.0.0.1:5000

📁 Project Structure
php
Copy
Edit
chess_swiss_manager/
│
├── app.py           # Core Flask app
├── run.py           # Entry point to run the app
├── templates/       # HTML templates
│   ├── index.html
│   ├── pairings.html
│   └── standings.html
├── static/          # (Optional) CSS/JS/images
├── dist/            # Contains the compiled .exe (after PyInstaller)
├── run.spec         # PyInstaller build spec
└── README.md
🔨 How to Build Executable Yourself (Optional)
Prerequisite:
Python 3.10+ installed

PyInstaller installed:

bash
Copy
Edit
pip install pyinstaller
Build command (Windows):
bash
Copy
Edit
pyinstaller --onefile --add-data "templates;templates" run.py
If you also use a static/ folder:

bash
Copy
Edit
pyinstaller --onefile --add-data "templates;templates" --add-data "static;static" run.py
The output .exe will be located in the dist/ directory.

✅ Notes
Standings are sorted by score and Buchholz tiebreak.

BYEs are automatically assigned when there's an odd number of players.

All data is stored in memory (session-based). Persistence is planned in future versions.

📌 Roadmap (Coming Soon)
Persistent storage with SQLite

Multiple tournaments

Player import/export (CSV)

Admin panel

📃 License
MIT License. Use freely, modify, and contribute!

🤝 Contributing
Pull requests and suggestions welcome. Let’s make this better together.

Copy
Edit

---





