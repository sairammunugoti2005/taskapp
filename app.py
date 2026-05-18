from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# DATABASE CONNECTION

conn = sqlite3.connect('tasks.db', check_same_thread=False)

cursor = conn.cursor()

# CREATE TABLE

cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks(
id INTEGER PRIMARY KEY AUTOINCREMENT,
task TEXT
)
""")

conn.commit()

# LOGIN PAGE

@app.route('/')

def login():
    return render_template('login.html')

# DASHBOARD

@app.route('/dashboard')

def dashboard():

    cursor.execute("SELECT * FROM tasks")

    tasks = cursor.fetchall()

    return render_template('dashboard.html', tasks=tasks)

# ADD TASK

@app.route('/add', methods=['POST'])

def add():

    task = request.form['task']

    cursor.execute(
        "INSERT INTO tasks(task) VALUES(?)",
        (task,)
    )

    conn.commit()

    return redirect('/dashboard')

# DELETE TASK

@app.route('/delete/<int:id>')

def delete(id):

    cursor.execute(
        "DELETE FROM tasks WHERE id=?",
        (id,)
    )

    conn.commit()

    return redirect('/dashboard')

# RUN SERVER

if __name__ == '__main__':
    app.run(debug=True)