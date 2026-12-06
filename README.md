# MediTrack – Medicine Expiry Tracker

MediTrack is a portfolio web application for managing medicine inventory and monitoring entered expiry dates.

## Features
- Dashboard with inventory statistics
- Add, edit and delete medicine records
- Search by medicine name, batch number or category
- Filter by expiry status
- Expired and 30-day expiry-window indicators
- Low-stock indicator (10 units or fewer)
- Chart.js inventory overview
- SQLite database persistence
- Responsive layout

## Tech stack
Python, Flask, SQLite, HTML, CSS, JavaScript and Chart.js.

## Run locally (Windows)

1. Install Python 3.
2. Open this folder in VS Code.
3. Open Terminal in the project folder.
4. Create a virtual environment:

   ```powershell
   python -m venv venv
   ```

5. Activate it:

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run this once in that terminal:

   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\venv\Scripts\Activate.ps1
   ```

6. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

7. Start the application:

   ```bash
   python app.py
   ```

8. Open http://127.0.0.1:5000 in your browser.

The SQLite database (`meditrack.db`) is created automatically on first run.

## Notes
- "Expiring Soon" means the entered expiry date is today through 30 days from today.
- "Expired" means the entered expiry date is before today.
- Low stock means quantity is 10 or fewer.
- This is an inventory tracking demo, not a clinical decision-support tool. Follow applicable pharmacy procedures for handling expired or near-expiry stock.
- Before deploying publicly, set a strong secret key using an environment variable and turn off Flask debug mode.

## GitHub
Do not commit your local `venv/`, database, or secrets. See `.gitignore`.
