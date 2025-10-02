# Blockchain Student Records (Django)

## What you get
- A Django project named `project` and app `records`.
- Simple Student model and a Block model to simulate an append-only ledger (basic blockchain-like hashing).
- Front page matching your screenshot: a centered card with Add Student and Search Student forms.
- Student detail page showing ledger blocks.

## How to run
1. Create a Python virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate  # on Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. Apply migrations and run the server:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```
3. Open http://127.0.0.1:8000/ in your browser.

## Notes
- This project is for demonstration and local testing. SECRET_KEY in settings.py should be replaced for production.
- The blockchain here is a simple append-only sequence of Block objects with SHA-256 hashes. It's not a distributed blockchain; it's a simulated ledger attached to each student.
