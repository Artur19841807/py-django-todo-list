# Todo List

Django web application for managing tasks and tags with CRUD operations, sidebar navigation, task sorting (is_done, -datetime), status toggling (Complete / Undo), and unit tests.

## Requirements

- Python 3.10+ (tested with the project virtual environment)
- Dependencies from requirements.txt

## Setup & Installation

1. Clone the repository and switch to the dev branch:

```bash
   git clone <repository-url>
   cd py-django-todo-list
   git checkout dev
```   
   
2. Create and activate a virtual environment:
```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # macOS / Linux:
   source venv/bin/activate
```
3. Install dependencies:
```bash
   pip install -r requirements.txt
```
4. Create a .env file (e.g. copy from .env.example) and set SECRET_KEY (and DEBUG, ALLOWED_HOSTS if needed):
```bash 
   SECRET_KEY=your-secret-key
   DEBUG=True
   ALLOWED_HOSTS=127.0.0.1,localhost
```
5. Apply migrations:
```bash
   python manage.py migrate
```
6. Run the development server:
```bash
   python manage.py runserver
```