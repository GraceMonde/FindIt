# FindIt

FindIt is a Django-based web application for managing posts, categories, user profiles, and claim requests. This guide will help you set up and run the project locally.

## Table of Contents

- [Features](#features)
- [Requirements](#requirements)
- [Installation](#installation)
- [Database Setup](#database-setup)
- [Running the Application](#running-the-application)
- [Media and Static Files](#media-and-static-files)
- [Running Tests](#running-tests)
- [Admin Access](#admin-access)
- [Project Structure](#project-structure)
- [Troubleshooting](#troubleshooting)

---

## Features

- User authentication and profiles
- Post creation with image uploads
- Category management
- Claim request handling
- Admin dashboard

## Requirements

- Python 3.8+
- MySQL Server
- pip (Python package manager)
- [Optional] Virtualenv

## Installation

1. **Clone the repository:**
   ```sh
   git clone <your-repo-url>
   cd findit
   ```

2. **Create and activate a virtual environment (recommended):**
   ```sh
   python -m venv env
   # On Windows:
   env\Scripts\activate
   # On macOS/Linux:
   source env/bin/activate
   ```

3. **Install dependencies:**
   ```sh
   pip install -r requirements.txt
   ```
   If `requirements.txt` does not exist, install manually:
   ```sh
   pip install django pymysql
   ```

## Database Setup

1. **Start your MySQL server.**

2. **Create a database named `findit`:**
   ```sql
   CREATE DATABASE findit CHARACTER SET UTF8MB4;
   ```

3. **Update database credentials in [`findit/settings.py`](findit/settings.py):**
   - `NAME`: `findit`
   - `USER`: your MySQL username 
   - `PASSWORD`: your MySQL password 
   - `HOST`: `localhost`
   - `PORT`: `3306`

4. **Apply migrations:**
   ```sh
   python manage.py makemigrations
   python manage.py migrate
   ```

## Running the Application

1. **Create a superuser for admin access:**
   ```sh
   python manage.py createsuperuser
   ```

2. **Start the development server:**
   ```sh
   python manage.py runserver
   ```

3. **Access the application:**
   - Main site: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
   - Admin panel: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

## Media and Static Files

- **Static files** are located in the `static/` directory.
- **Uploaded images** are stored in `media/items/`.
- During development, Django serves these automatically if `DEBUG = True`.

## Running Tests

To run unit and integration tests:
```sh
python manage.py test
```

## Admin Access

- Visit [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)
- Log in with the superuser credentials you created.

## Project Structure

```
findit/
├── base/
│   ├── admin.py
│   ├── models.py
│   ├── views/
│   ├── templates/
│   └── ...
├── findit/
│   ├── settings.py
│   ├── urls.py
│   └── ...
├── media/
│   └── items/
├── static/
│   └── assets/
├── templates/
│   ├── base.html
│   └── dashboard_base.html
├── manage.py
└── README.md
```

## Troubleshooting

- **MySQL errors:** Ensure MySQL is running and credentials in `settings.py` are correct.
- **Static/media files not loading:** Make sure `DEBUG = True` in `settings.py` during development.
- **Missing dependencies:** Run `pip install -r requirements.txt` again.

---

