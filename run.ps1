# Run setup, ingest data, and start Streamlit (Windows PowerShell)
# Usage: Right-click > Run with PowerShell, or execute in an elevated terminal

python -m venv venv
.\venv\Scripts\python -m pip install --upgrade pip
.\venv\Scripts\pip install -r requirements.txt
.\venv\Scripts\python ingest.py
.\venv\Scripts\streamlit run app.py
