# Virex Media – Client Portal

## Project Overview
This project is a web-based Client Portal built for Virex Media to improve transparency and communication between the company and its clients. Clients can securely log in to view their assigned projects, current status, and project details, while administrators can manage clients and projects from a centralized dashboard.

The application is developed as a functional MVP focusing on core client–admin workflow, clean architecture, and scalability.

---

## Features

### Client
- Secure login
- View assigned projects
- Check project status and details
- Logout functionality

### Admin
- Secure admin login
- Create and manage projects
- Assign projects to clients
- Update project status
- View all projects

---

## Tech Stack
- Backend: Python (Flask)
- Database: SQLite
- ORM: SQLAlchemy
- Authentication: Flask-Login
- Frontend: HTML, CSS (Flask Templates)

---

## How to Run Locally

### 1. Clone the repository
```bash
git clone <repository-url>
cd virex-client-portal
```
### 2. Create and activate virtual environment
```bash
python -m venv venv
venv\Scripts\activate   # Windows
```
### 3. Install dependencies
```bash 
pip install -r requirements.txt
```
### 4. Create demo users
```bash
python create_users.py
```
### 5. Run the application
```bash 
python app.py
```
Open browser and go to:
http://127.0.0.1:5000
