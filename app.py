import os
from flask import Flask, render_template, request, session, redirect, url_for
import mysql.connector
from dotenv import load_dotenv
# IMPOR BARU: Pustaka keamanan bawaan Flask/Werkzeug
from werkzeug.security import generate_password_hash, check_password_hash

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'dev_key_default')

db_config = {
    'user': os.getenv('DB_USER'),
    'password': os.getenv('DB_PASS'),
    'host': os.getenv('DB_HOST'),
    'database': os.getenv('DB_NAME')
}

@app.route('/')
def home():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))

    error = None
    if request.method == 'POST':
        username_input = request.form['username']
        password_input = request.form['password'] # Ini masih teks biasa (misal: '12345')
        
        try:
            conn = mysql.connector.connect(**db_config)
            cursor = conn.cursor(dictionary=True)
            
            # LOGIKA BARU:
            # 1. Jangan cari password di SQL. Cari Usernamenya saja.
            query = "SELECT * FROM users WHERE username = %s"
            cursor.execute(query, (username_input,))
            account = cursor.fetchone()
            
            cursor.close()
            conn.close()
            
            if account:
                # 2. Verifikasi Hash di Python
                # check_password_hash(Hash_di_DB, Password_Input_Form)
                stored_hash = account['password']
                
                if check_password_hash(stored_hash, password_input):
                    # Jika cocok, login sukses
                    session['username'] = account['username']
                    session['user_id'] = account['id']
                    return redirect(url_for('dashboard'))
                else:
                    # Password salah
                    error = 'Password salah.'
            else:
                # Username tidak ditemukan
                error = 'Username tidak ditemukan.'
                
        except mysql.connector.Error as err:
            error = f"Database Error: {err}"
    
    return render_template('login.html', error=error)

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session: return redirect(url_for('login'))
    return render_template('dashboard.html', user=session.get('username'))

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# --- UTILITAS UNTUK MEMBUAT USER BARU (JALANKAN MANUAL JIKA PERLU) ---
# Kau bisa pakai fungsi ini nanti kalau bikin fitur Register
# hashed_pw = generate_password_hash('password_rahasia')

if __name__ == "__main__":
    app.run(debug=True)