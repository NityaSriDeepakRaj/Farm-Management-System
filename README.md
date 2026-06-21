# Farm Management System

A beautiful, comprehensive web application designed to manage daily farm operations, including farmer registries, crops, workers, equipment, fertilizers, irrigation schedules, and sales analytics.

This project is built using:
- **Frontend**: HTML5, Vanilla JavaScript, CSS3 (with Bootstrap 5 & Font Awesome Icons). All data is loaded and saved via the Flask REST API connected to MySQL.
- **Backend**: Python, Flask, SQLAlchemy, PyMySQL. Connects to a MySQL database (pre-configured for standard XAMPP environments).

---

## Running the Project in VS Code

We have pre-configured VS Code workspace settings, launch profiles, tasks, and extension recommendations for this project.

### 1. Prerequisites
- **Python 3.x**: Ensure you have Python installed and added to your system path.
- **MySQL Database**: The backend is configured for standard XAMPP/WampServer settings:
  - Host: `localhost`
  - Port: `3306`
  - User: `root`
  - Password: *(blank)*
  - Database Name: `farm_management` (Create this database in phpMyAdmin/MySQL before running).

### 2. Recommended Extensions
When you open this project folder in VS Code, you will see a prompt recommending the following extensions:
- **Python & Debugpy** (by Microsoft): For running and debugging the Python backend.
- **Live Server** (by Ritwick Dey): For hosting the frontend pages locally with live-reload capability.

### 3. Step-by-Step Setup

#### Step A: Install Python Dependencies
1. Open the Command Palette in VS Code (`Ctrl` + `Shift` + `P`).
2. Type **Tasks: Run Task** and press Enter.
3. Select **Install Python Dependencies** (which runs `pip install -r requirements.txt`).

#### Step B: Initialize the MySQL Database
1. Ensure your MySQL server (like XAMPP Apache & MySQL) is running.
2. Open your MySQL client (e.g., http://localhost/phpmyadmin) and create a database named `farm_management`.
3. Open the Command Palette in VS Code (`Ctrl` + `Shift` + `P`).
4. Type **Tasks: Run Task** and press Enter.
5. Select **Seed Database (Initialize schema & data)** (which runs `python backend/seed.py`).

#### Step C: Run the Backend Flask API
1. Press `F5` (or go to the **Run and Debug** view on the sidebar).
2. Choose the **Python: Flask Backend (via app.py)** configuration from the dropdown.
3. Click the green Play button or press `F5` to start debugging.
4. The backend API will be running at: `http://localhost:5000/`

#### Step D: Open the App
Once the Flask backend is running, open your browser to:

**http://127.0.0.1:5000/**

Flask serves both the frontend pages and the API from the same origin. All add/delete actions on any page are saved directly to MySQL.

*Note: The login page uses sessionStorage for session state only — all farm data comes from MySQL.*

### 4. Running Both Backend & Frontend Simultaneously
We have included a compound launcher:
- Under the **Run and Debug** dropdown, select **Run Full App (Flask Backend + Frontend)** and run it. This will automatically start the Python Flask backend and open `login.html` in Chrome!
