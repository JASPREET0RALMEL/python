# ==========================================
# BACKEND: Flask API with SQLite & YFinance
# File: backend/app.py
# ==========================================

from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
import yfinance as yf
import os

app = Flask(__name__)
CORS(app) # Allow frontend to communicate with backend

# --- DATABASE CONFIGURATION ---
DB_NAME = "simulator.db"

def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn
    
def init_db():
    """Initializes the SQLite database tables."""
    with get_db() as conn:
        # User table: starting balance is $100,000.00
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                balance REAL DEFAULT 100000.0
            )
        """)
        # Portfolio table: tracking stock holdings
        conn.execute("""
            CREATE TABLE IF NOT EXISTS portfolio (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                ticker TEXT NOT NULL,
                shares INTEGER NOT NULL,
                avg_price REAL NOT NULL,
                FOREIGN KEY(user_id) REFERENCES users(id)
            )
        """)
    print("Database initialized successfully.")

# Initialize the DB on script startup
if not os.path.exists(DB_NAME):
    init_db()

# --- API ROUTES ---

@app.route('/api/register', methods=['POST'])
def register():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    try:
        with get_db() as conn:
            cursor = conn.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
            user_id = cursor.lastrowid
            return jsonify({"success": True, "user_id": user_id, "username": username, "balance": 100000.0})
    except sqlite3.IntegrityError:
        return jsonify({"success": False, "message": "Username already exists."}), 400

@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    with get_db() as conn:
        user = conn.execute("SELECT * FROM users WHERE username = ? AND password = ?", 
                            (data['username'], data['password'])).fetchone()
        if user:
            return jsonify({
                "success": True, 
                "user_id": user['id'], 
                "username": user['username'], 
                "balance": user['balance']
            })
    return jsonify({"success": False, "message": "Invalid credentials."}), 401

@app.route('/api/stock/<ticker>', methods=['GET'])
def get_stock(ticker):
    """Fetches real data from Yahoo Finance."""
    try:
        stock = yf.Ticker(ticker.upper())
        hist = stock.history(period="1mo")
        if hist.empty:
            return jsonify({"success": False, "message": "Stock not found."}), 404
        
        prices = hist['Close'].tolist()
        dates = hist.index.strftime('%Y-%m-%d').tolist()
        
        return jsonify({
            "success": True,
            "ticker": ticker.upper(),
            "name": stock.info.get('shortName', ticker.upper()),
            "price": round(prices[-1], 2),
            "history": {"dates": dates, "prices": [round(p, 2) for p in prices]}
        })
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

@app.route('/api/portfolio/<int:user_id>', methods=['GET'])
def get_portfolio(user_id):
    with get_db() as conn:
        user = conn.execute("SELECT balance FROM users WHERE id = ?", (user_id,)).fetchone()
        holdings = conn.execute("SELECT * FROM portfolio WHERE user_id = ?", (user_id,)).fetchall()
        return jsonify({
            "balance": user['balance'],
            "holdings": [dict(h) for h in holdings]
        })

@app.route('/api/trade', methods=['POST'])
def trade():
    data = request.json # {user_id, ticker, shares, price, type: 'buy'/'sell'}
    uid = data['user_id']
    ticker = data['ticker'].upper()
    shares = int(data['shares'])
    price = float(data['price'])
    cost = shares * price

    with get_db() as conn:
        user = conn.execute("SELECT balance FROM users WHERE id = ?", (uid,)).fetchone()
        if data['type'] == 'buy':
            if user['balance'] < cost:
                return jsonify({"success": False, "message": "Insufficient funds."}), 400
            
            # Update Balance
            conn.execute("UPDATE users SET balance = balance - ? WHERE id = ?", (cost, uid))
            # Update Portfolio
            existing = conn.execute("SELECT * FROM portfolio WHERE user_id = ? AND ticker = ?", (uid, ticker)).fetchone()
            if existing:
                new_shares = existing['shares'] + shares
                new_avg = ((existing['shares'] * existing['avg_price']) + cost) / new_shares
                conn.execute("UPDATE portfolio SET shares = ?, avg_price = ? WHERE id = ?", (new_shares, new_avg, existing['id']))
            else:
                conn.execute("INSERT INTO portfolio (user_id, ticker, shares, avg_price) VALUES (?, ?, ?, ?)", (uid, ticker, shares, price))
        
        else: # Sell
            existing = conn.execute("SELECT * FROM portfolio WHERE user_id = ? AND ticker = ?", (uid, ticker)).fetchone()
            if not existing or existing['shares'] < shares:
                return jsonify({"success": False, "message": "Not enough shares."}), 400
            
            conn.execute("UPDATE users SET balance = balance + ? WHERE id = ?", (cost, uid))
            new_shares = existing['shares'] - shares
            if new_shares == 0:
                conn.execute("DELETE FROM portfolio WHERE id = ?", (existing['id'],))
            else:
                conn.execute("UPDATE portfolio SET shares = ? WHERE id = ?", (new_shares, existing['id']))

        conn.commit()
        updated_user = conn.execute("SELECT balance FROM users WHERE id = ?", (uid,)).fetchone()
        return jsonify({"success": True, "new_balance": updated_user['balance']})

if __name__ == '__main__':
    app.run(debug=True, port=5000)