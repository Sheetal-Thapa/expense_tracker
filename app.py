import json
import os
from datetime import datetime
from functools import wraps
from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = 'expense_tracker_secret_key_2024'

USERS_FILE = 'users.json'
EXPENSES_FILE = 'expenses.json'

CATEGORIES = ['Food', 'Transport', 'Entertainment', 'Bills', 'Shopping', 'Health', 'Others']

def load_json(filepath, default):
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            return json.load(f)
    return default

def save_json(filepath, data):
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)

def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated

# ── Auth Routes ──────────────────────────────────────────────────────────────

@app.route('/')
def index():
    if 'user' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        data = request.get_json()
        users = load_json(USERS_FILE, {})
        username = data.get('username', '').strip()
        password = data.get('password', '')
        if username in users and check_password_hash(users[username]['password'], password):
            session['user'] = username
            session['name'] = users[username].get('name', username)
            return jsonify({'success': True})
        return jsonify({'success': False, 'error': 'Invalid username or password'})
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        data = request.get_json()
        users = load_json(USERS_FILE, {})
        username = data.get('username', '').strip()
        password = data.get('password', '')
        name = data.get('name', '').strip()
        if not username or not password or not name:
            return jsonify({'success': False, 'error': 'All fields required'})
        if username in users:
            return jsonify({'success': False, 'error': 'Username already exists'})
        users[username] = {
            'password': generate_password_hash(password),
            'name': name,
            'created': datetime.now().strftime('%Y-%m-%d')
        }
        save_json(USERS_FILE, users)
        session['user'] = username
        session['name'] = name
        return jsonify({'success': True})
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# ── Dashboard ────────────────────────────────────────────────────────────────

@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html', name=session['name'])

# ── Expense API ──────────────────────────────────────────────────────────────

def get_user_expenses():
    all_expenses = load_json(EXPENSES_FILE, {})
    return all_expenses.get(session['user'], [])

def save_user_expenses(expenses):
    all_expenses = load_json(EXPENSES_FILE, {})
    all_expenses[session['user']] = expenses
    save_json(EXPENSES_FILE, all_expenses)

@app.route('/api/expenses', methods=['GET'])
@login_required
def get_expenses():
    expenses = get_user_expenses()
    month = request.args.get('month')  # format: YYYY-MM
    if month:
        expenses = [e for e in expenses if e['date'].startswith(month)]
    return jsonify(expenses)

@app.route('/api/expenses', methods=['POST'])
@login_required
def add_expense():
    data = request.get_json()
    expenses = get_user_expenses()
    entry = {
        'id': int(datetime.now().timestamp() * 1000),
        'amount': float(data['amount']),
        'category': data['category'],
        'description': data.get('description', ''),
        'date': data.get('date', datetime.now().strftime('%Y-%m-%d'))
    }
    expenses.append(entry)
    save_user_expenses(expenses)
    return jsonify({'success': True, 'expense': entry})

@app.route('/api/expenses/<int:expense_id>', methods=['DELETE'])
@login_required
def delete_expense(expense_id):
    expenses = get_user_expenses()
    expenses = [e for e in expenses if e['id'] != expense_id]
    save_user_expenses(expenses)
    return jsonify({'success': True})

@app.route('/api/expenses/<int:expense_id>', methods=['PUT'])
@login_required
def edit_expense(expense_id):
    data = request.get_json()
    expenses = get_user_expenses()
    for e in expenses:
        if e['id'] == expense_id:
            e['amount'] = float(data.get('amount', e['amount']))
            e['category'] = data.get('category', e['category'])
            e['description'] = data.get('description', e['description'])
            e['date'] = data.get('date', e['date'])
            break
    save_user_expenses(expenses)
    return jsonify({'success': True})

@app.route('/api/summary', methods=['GET'])
@login_required
def get_summary():
    expenses = get_user_expenses()
    month = request.args.get('month', datetime.now().strftime('%Y-%m'))
    monthly = [e for e in expenses if e['date'].startswith(month)]
    by_category = {}
    for cat in CATEGORIES:
        by_category[cat] = sum(e['amount'] for e in monthly if e['category'] == cat)
    total = sum(e['amount'] for e in monthly)

    # Monthly totals for trend chart (last 6 months)
    monthly_totals = {}
    for e in expenses:
        m = e['date'][:7]
        monthly_totals[m] = monthly_totals.get(m, 0) + e['amount']

    return jsonify({
        'total': total,
        'by_category': by_category,
        'monthly_totals': monthly_totals,
        'count': len(monthly)
    })

@app.route('/api/months', methods=['GET'])
@login_required
def get_months():
    expenses = get_user_expenses()
    months = sorted(set(e['date'][:7] for e in expenses), reverse=True)
    return jsonify(months)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
