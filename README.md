# 💸 ExpenseIQ — Smart Expense Tracker

A full-stack expense tracking web app built with **Python (Flask)**, **HTML**, and **CSS**.

## ✨ Features

- 🔐 **User Authentication** — Register & login with hashed passwords
- 📊 **Interactive Dashboard** — Doughnut chart (by category) + bar chart (6-month trend)
- 📋 **Expense Table** — Add, edit, delete, search expenses
- 🗂️ **6 Categories** — Food, Transport, Entertainment, Bills, Shopping, Health, Others
- 📅 **Month Filter** — Browse expenses by any past or current month
- 📈 **Stats Cards** — Total spent, top category, daily average, categories used
- 💾 **Persistent Storage** — All data saved to JSON files per user
- 🎨 **Polished UI** — Warm editorial aesthetic with Syne + DM Sans fonts

## 🚀 Setup & Run

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the app:**
   ```bash
   python app.py
   ```

3. **Open in browser:**
   ```
   http://localhost:5000
   ```

## 📁 Project Structure

```
expense_tracker/
├── app.py                  # Flask backend (routes, auth, API)
├── requirements.txt        # Python dependencies
├── users.json              # Auto-created: user accounts
├── expenses.json           # Auto-created: expense data
└── templates/
    ├── login.html          # Login page
    ├── register.html       # Registration page
    └── dashboard.html      # Main dashboard
```

## 🔌 API Endpoints

| Method | Route | Description |
|--------|-------|-------------|
| POST | `/login` | Authenticate user |
| POST | `/register` | Create new account |
| GET | `/dashboard` | Main app view |
| GET | `/api/expenses?month=YYYY-MM` | Get expenses |
| POST | `/api/expenses` | Add expense |
| PUT | `/api/expenses/<id>` | Edit expense |
| DELETE | `/api/expenses/<id>` | Delete expense |
| GET | `/api/summary?month=YYYY-MM` | Get stats & chart data |
| GET | `/api/months` | Get months with data |

## 🛠️ Tech Stack

- **Backend:** Python 3, Flask, Werkzeug
- **Frontend:** Vanilla JS, Chart.js 4
- **Styling:** Pure CSS (custom, no frameworks)
- **Storage:** JSON files (easily swappable to SQLite)

## 📌 Resume Notes

- Implements **REST API design** with proper HTTP methods
- Uses **password hashing** (Werkzeug PBKDF2) for security
- **Session-based authentication** with Flask sessions
- **Decorator pattern** (`login_required`) for route protection
- Clean **MVC separation** — routes, data layer, templates
- **Responsive design** principles and CSS variables
