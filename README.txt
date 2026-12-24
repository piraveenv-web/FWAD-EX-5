SPICE GARDEN - DJANGO RESTAURANT WEBSITE

1. Install Python.
2. Open this project folder in VS Code.
3. Open Terminal and run:
   python -m venv venv
4. Activate the virtual environment in Windows PowerShell:
   .\venv\Scripts\Activate.ps1
   If activation is blocked, run:
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\venv\Scripts\Activate.ps1
5. Install Django:
   python -m pip install django
6. Create database tables:
   python manage.py migrate
7. Start the website:
   python manage.py runserver
8. Open http://127.0.0.1:8000/

PAGES:
- Home
- Menu (12 food items)
- Administration (6 team members and photos)
- Contact Us

TECHNOLOGY:
Python, Django, HTML and self-written CSS. No external front-end framework/library.

COLOUR SCHEME FOR REPORT:
Dark brown (#24150f), warm orange (#c56a24), golden yellow (#f2a541), and cream (#fffaf3).
The colours create a warm, welcoming restaurant appearance.

NOTE:
The sample home-page image was not attached in the question, so this project uses an original restaurant-style banner. Replace the sample banner if your instructor provided a specific reference image. The food/team photos and banner use image URLs and need an internet connection.
