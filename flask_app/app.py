from flask import Flask, render_template, request, jsonify, redirect, url_for, session, flash
import yfinance as yf
import pandas as pd
import numpy as np
from flask_bcrypt import Bcrypt
from old_files.db_config import get_connection
## removed stock_api import

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Change this for production
bcrypt = Bcrypt(app)

# ------------------ CAPM & Finance API ------------------
def trailing_cagr(series, years):
    if len(series) < 2:
        return None
    start = series.iloc[0]
    end = series.iloc[-1]
    # Ensure start and end are scalars, not Series
    if hasattr(start, 'item'):
        start = start.item()
    if hasattr(end, 'item'):
        end = end.item()
    if start <= 0 or end <= 0:
        return None
    return (end / start) ** (1 / years) - 1

def fetch_adj_close(ticker, period="5y", interval="1d"):
    try:
        data = yf.download(ticker, period=period, interval=interval, auto_adjust=True, progress=False)
    except Exception as e:
        return None, f"yfinance error: {e}"
    if data is None or data.empty:
        return None, "no data returned (invalid symbol or no history for given period/interval)"
    if "Close" not in data.columns:
        return None, "missing Close column in response"
    return data["Close"], None

def compute_beta_with_reason(asset_close, market_close):
    a = pd.Series(asset_close).dropna()
    m = pd.Series(market_close).dropna()
    idx = a.index.intersection(m.index)
    if len(idx) == 0:
        return None, "no overlapping trading days between asset and market"
    a = a.loc[idx]
    m = m.loc[idx]
    if len(idx) < 30:
        return None, f"not enough overlapping observations: {len(idx)} (< 30)"
    df = pd.DataFrame({"a": np.log(a).diff(), "m": np.log(m).diff()}).replace([np.inf, -np.inf], np.nan).dropna()
    if df.empty:
        return None, "returns are empty after diff (constant prices or gaps)"
    var_m = df["m"].var()
    if var_m == 0 or pd.isna(var_m):
        return None, "market variance is zero/NaN over the selected period"
    cov = df.cov().loc["a", "m"]
    if pd.isna(cov):
        return None, "covariance is NaN"
    return float(cov / var_m), None

# ------------------ Public Pages ------------------
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/one-page')
def one_page():
    return render_template('one-page.html')

# ------------------ Form Page ------------------
@app.route('/form')
def show_form():
    return render_template('form.html')

@app.route('/submit_form', methods=['POST'])
def submit_form():
    age = request.form['age']
    income = request.form['income']
    goal = request.form['goal']
    risk = request.form['risk']
    horizon = request.form['horizon']
    knowledge = request.form['knowledge']

    conn = get_connection()
    with conn:
        with conn.cursor() as cursor:
            cursor.execute("""
                INSERT INTO risk_profiles (age, income, goal, risk, horizon, knowledge)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (age, income, goal, risk, horizon, knowledge))
            conn.commit()

    if risk.startswith("High"):
        recommendation = "Aggressive Portfolio (80% stocks, 20% bonds)"
    elif risk.startswith("Medium"):
        recommendation = "Balanced Portfolio (60% stocks, 40% bonds)"
    else:
        recommendation = "Conservative Portfolio (30% stocks, 70% bonds)"

    return render_template("result.html", data={
        'age': age,
        'income': income,
        'goal': goal,
        'risk': risk,
        'horizon': horizon,
        'knowledge': knowledge
    }, recommendation=recommendation)

# ------------------ Auth System ------------------
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = bcrypt.generate_password_hash(request.form['password'])

        conn = get_connection()
        with conn:
            with conn.cursor() as cursor:
                cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
                if cursor.fetchone():
                    flash('Email already registered!', 'warning')
                    return redirect(url_for('register'))

                cursor.execute("INSERT INTO users (name, email, password) VALUES (%s, %s, %s)",
                               (name, email, password))
                conn.commit()
        flash('Registered successfully. Please log in.', 'success')
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password_input = request.form['password']

        conn = get_connection()
        with conn:
            with conn.cursor() as cursor:
                cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
                user = cursor.fetchone()
                if user and bcrypt.check_password_hash(user['password'], password_input):
                    session['user_id'] = user['id']
                    session['user_name'] = user['name']
                    return redirect(url_for('dashboard'))
                else:
                    flash('Invalid email or password', 'danger')
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('dashboard.html', name=session['user_name'])

@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully.', 'info')
    return redirect(url_for('login'))

## removed stock search and info routes

# ------------------ CAPM API Endpoints ------------------
@app.route("/capm")
def capm_home():
    return render_template("capm.html")

@app.route("/api/ping-ticker")
def ping_ticker():
    ticker = request.args.get("ticker", "")
    period = request.args.get("period", "6mo")
    interval = request.args.get("interval", "1d")
    series, err = fetch_adj_close(ticker, period=period, interval=interval)
    if series is None:
        return jsonify({"ok": False, "reason": err or "unknown"})
    return jsonify({"ok": True, "n_points": int(series.shape[0])})

@app.route("/api/market")
def api_market():
    market = request.args.get("market", "^GSPC")
    rf_ticker = request.args.get("rf", "^TNX")

    rf_close, rf_err = fetch_adj_close(rf_ticker, period="5d", interval="1d")
    rf_percent = float(rf_close.iloc[-1]) if rf_close is not None else None

    m_1y, _ = fetch_adj_close(market, period="1y", interval="1d")
    m_5y, _ = fetch_adj_close(market, period="5y", interval="1mo")

    if m_1y is not None and len(m_1y) > 1:
        market_ret_1y = (m_1y.iloc[-1] / m_1y.iloc[0] - 1) * 100
    else:
        market_ret_1y = None

    if m_5y is not None and len(m_5y) > 12:
        years = max(1, (m_5y.index[-1] - m_5y.index[0]).days / 365.25)
        cagr = trailing_cagr(m_5y, years)
        market_ret_5y_cagr = None if cagr is None else cagr * 100
    else:
        market_ret_5y_cagr = None

    return jsonify({
        "risk_free": rf_percent,
        "market_return_1y": market_ret_1y,
        "market_return_5y_cagr": market_ret_5y_cagr
    })

@app.route("/api/beta")
def api_beta():
    ticker = request.args.get("ticker")
    market = request.args.get("market", "^GSPC")
    period = request.args.get("period", "5y")
    interval = request.args.get("interval", "1d")

    if not ticker:
        return jsonify({"error": "ticker is required"}), 400

    asset_close, a_err = fetch_adj_close(ticker, period=period, interval=interval)
    if asset_close is None:
        return jsonify({"beta": None, "reason": f"asset: {a_err}"})

    market_close, m_err = fetch_adj_close(market, period=period, interval=interval)
    if market_close is None:
        return jsonify({"beta": None, "reason": f"market: {m_err}"})

    beta, reason = compute_beta_with_reason(asset_close, market_close)
    return jsonify({"beta": None if beta is None else float(beta), "reason": reason})

if __name__ == "__main__":
    app.run(debug=True)
