# C2 Command Center

A secure operational platform designed to centralize incident management, patrol deployment, interventions, arrests, evidence tracking, and operational reporting within a police command post.

## 🚀 Live Demo
**[Launch Live Demo](https://postepolice.onrender.com)**

### Demo Credentials (Role-Based Access)
- **Admin Role** (Full access, configuration, and dashboard)
  - **Username:** dmin
  - **Password:** dmin123
- **Agent Role** (Operational management)
  - **Username:** gent
  - **Password:** gent123

## 🛠️ Tech Stack
- **Backend:** Python, Django (MVT Architecture)
- **Database:** PostgreSQL (Production) / SQLite (Local)
- **Frontend:** HTML5, CSS3 (Vanilla), JavaScript, Chart.js
- **Reporting:** ReportLab (PDF Generation), Pandas (Excel Import)
- **Deployment:** Render, Gunicorn, WhiteNoise

## 🎯 Key Features
- **Operational Dashboard:** Real-time metrics and Chart.js analytics for command oversight.
- **Incident & Patrol Management:** Track units, map interventions, and monitor field ops.
- **Arrest & Evidence Management:** Digitized logs for suspect custody and evidence tracking.
- **Automated Reporting:** Generates comprehensive PDF reports at the end of every session.
- **Excel Data Import:** Upload massive datasets for Wanted Persons (Blacklist) instantly.

## ⚙️ Running Locally
1. Clone the repository: git clone <your-repo-url>
2. Create virtual environment: python -m venv venv
3. Activate environment:
   - Windows: env\\Scripts\\activate
   - Linux/Mac: source venv/bin/activate
4. Install dependencies: pip install -r requirements.txt
5. Run migrations: python manage.py migrate
6. Populate Demo Data: python manage.py inject_demo_data
7. Start server: python manage.py runserver
