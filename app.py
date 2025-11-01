from flask import Flask, render_template, request, redirect, url_for, flash, session
import pandas as pd
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
import plotly
import json
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this to a secure secret key

# Database initialization
def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users
                (id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL)''')
    c.execute('''CREATE TABLE IF NOT EXISTS files
                (id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT NOT NULL,
                upload_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                user_id INTEGER,
                FOREIGN KEY (user_id) REFERENCES users (id))''')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def index():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('dashboard.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        
        try:
            c.execute("INSERT INTO users (username, password) VALUES (?, ?)",
                     (username, generate_password_hash(password)))
            conn.commit()
            flash('Registration successful! Please login.')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Username already exists!')
        finally:
            conn.close()
            
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE username = ?", (username,))
        user = c.fetchone()
        conn.close()
        
        if user and check_password_hash(user[2], password):
            session['user_id'] = user[0]
            return redirect(url_for('index'))
        flash('Invalid username or password')
        
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('user_id', None)
    return redirect(url_for('login'))

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    # Handle clear request
    if 'clear' in request.form:
        session.pop('charts', None)
        session.pop('stats', None)
        flash('Data cleared. Please upload a new file.')
        return redirect(url_for('index'))
    
    if 'file' not in request.files:
        flash('No file selected')
        return redirect(url_for('index'))
        
    file = request.files['file']
    if file.filename == '':
        flash('No file selected')
        return redirect(url_for('index'))
        
    if file and file.filename.endswith('.csv'):
        # Save file info to database
        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        c.execute("INSERT INTO files (filename, user_id) VALUES (?, ?)",
                 (file.filename, session['user_id']))
        conn.commit()
        conn.close()
        
        # Process the CSV file
        df = pd.read_csv(file)
        
        # Generate basic statistics
        stats = {
            'row_count': len(df),
            'column_count': len(df.columns),
            'numeric_columns': df.select_dtypes(include=['int64', 'float64']).columns.tolist()
        }
        
        # Create sample visualizations
        numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns
        if len(numeric_cols) > 0:
            # Bar chart for the first numeric column
            bar_data = df[numeric_cols[0]].value_counts().head(10)
            bar_chart = {
                'data': [{'x': bar_data.index.tolist(),
                         'y': bar_data.values.tolist(),
                         'type': 'bar'}],
                'layout': {'title': f'Top 10 values in {numeric_cols[0]}'}
            }
            
            # Line chart for the first numeric column
            line_data = df[numeric_cols[0]].sort_values()
            line_chart = {
                'data': [{'y': line_data.values.tolist(),
                         'type': 'line'}],
                'layout': {'title': f'Distribution of {numeric_cols[0]}'}
            }
            
            # Convert the plots to JSON
            charts = {
                'bar_chart': json.dumps(bar_chart, cls=plotly.utils.PlotlyJSONEncoder),
                'line_chart': json.dumps(line_chart, cls=plotly.utils.PlotlyJSONEncoder)
            }
            
            session['charts'] = charts
            session['stats'] = stats
            
            flash('File uploaded and processed successfully!')
        else:
            flash('No numeric columns found in the CSV file!')
            
    else:
        flash('Please upload a CSV file')
        
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)