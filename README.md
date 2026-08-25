# 🚗 Parking-App

Parking-App is a Python/Flask web application for managing and reserving parking spaces through a simple interactive dashboard. Parking availability and reservations are stored locally using SQLite, allowing data to persist between sessions.

## 📌 Features

* **Interactive Dashboard** — View parking spaces and their current availability.
* **Spot Reservations** — Select and reserve available parking spaces.
* **Availability Tracking** — Quickly see which parking spots are available or occupied.
* **Persistent Storage** — Parking and reservation data is stored using SQLite.
* **Simple Web Interface** — Clean frontend built with HTML and CSS.

## 🛠️ Tech Stack

* **Backend:** Python, Flask
* **Database:** SQLite
* **ORM:** Flask-SQLAlchemy
* **Frontend:** HTML5, CSS3

## 🚀 Getting Started

Follow the steps below to run Parking-App locally.

### Prerequisites

Make sure you have the following installed:

* Python
* pip
* Git

### Installation

1. Clone the repository:

```bash
git clone https://github.com/Leavemevlx/Parking-App.git
```

2. Navigate into the project folder:

```bash
cd Parking-App
```

3. Install the required dependencies:

```bash
pip install flask flask-sqlalchemy
```

4. Start the Flask application:

```bash
python app.py
```

5. Open your browser and go to:

```text
http://127.0.0.1:5000/
```

## 📂 Project Structure

```text
Parking-App/
│
├── instance/
│   └── ...                 # SQLite database files
│
├── templates/
│   └── ...                 # HTML templates
│
├── app.py                  # Main Flask application and backend logic
└── README.md               # Project documentation
```

## 💾 Database

Parking-App uses **SQLite** with **Flask-SQLAlchemy** to manage application data. The database stores parking space information and reservation data so that changes remain available after restarting the application.

## ▶️ Running the Application

After starting the server with:

```bash
python app.py
```

Flask will run the application locally. Visit:

```text
http://127.0.0.1:5000/
```

to access the parking dashboard.
