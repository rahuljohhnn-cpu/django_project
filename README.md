# Tuition Centre Student Record System

**Name:** RAHUL JOHN  
**Register Number:** CCE25CSBS048  
**Organisation:** Ziuke Infotech (OPC) Private Limited  
Django project `tuitionproject` with app `students` (CRUD for students).  

## How to run (beginner steps)

1. Install Python 3.10+ and open a terminal inside this folder (where `manage.py` is).
2. (Recommended) Create a virtual environment:
   - Windows: `python -m venv venv` then `venv\Scripts\activate`
   - Mac/Linux: `python3 -m venv venv` then `source venv/bin/activate`
3. Install Django: `pip install -r requirements.txt`
4. Create the database tables: `python manage.py migrate`
5. Start the server: `python manage.py runserver`
6. Open http://127.0.0.1:8000/ in your browser.

## Pages
| URL | Purpose |
|-----|---------|
| `/` | Home page |
| `/add/` | Add student (Create) |
| `/students/` | All students (Read) |
| `/edit/<id>/` | Edit student (Update) |
| `/delete/<id>/` | Delete student (Delete) |
| `/admin/` | Django admin (optional: `python manage.py createsuperuser`) |

## Task 1(d): Django welcome page
The rocket "welcome" page only appears while `urls.py` is still the default.
To get your screenshot: temporarily replace the `path('', include('students.urls'))`
line in `tuitionproject/urls.py` with `# path(...)`, run the server, take the screenshot,
then undo the change.

## Upload to GitHub (before 1st August 2026)
```
git init
git add .
git commit -m "Tuition Centre Student Record System"
git branch -M main
git remote add origin https://github.com/<your-username>/<repo-name>.git
git push -u origin main
```
