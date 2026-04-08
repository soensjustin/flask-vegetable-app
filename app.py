"""
Name: Justin Soens
Date: 3-21-2026
CRN: 23199
Class: CIS 226 Advanced Python Programming
Estimated Time: 3 hours
"""

"""
User Documentation
To use this program, first run the app.py file in the terminal. Next, open a web browser 
and navigate to http://127.0.0.1:5000 . The homepage will appear and display a list of 
all vegetables currently stored in the database along with their quantities. To add a 
new vegetable, the "Add Vegetable" link opens a form. Enter the vegetable name and 
quantity into the form and submit it. After submitting, the program will redirect back 
to the homepage where the newly added vegetable will appear within the list. All data 
is stored in an SQLite database, so the information will persist even after the program 
is stopped and restarted.

"""


from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)


def get_db_connection():
    """This creates and returns a database connection."""
    conn = sqlite3.connect("vegetables.db")
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    """This creates the vegetables table if it does not exist."""
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS vegetables (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            quantity INTEGER NOT NULL
        )
    """)
    conn.commit()
    conn.close()


@app.route("/")
def home():
    """This displays all vegetables from the database."""
    conn = get_db_connection()
    vegetables = conn.execute("SELECT * FROM vegetables").fetchall()
    conn.close()
    return render_template("index.html", vegetables=vegetables)


@app.route("/add", methods=["GET", "POST"])
def add():
    """This adds a new vegetable to the database."""
    if request.method == "POST":
        name = request.form["name"]
        quantity = request.form["quantity"]

        conn = get_db_connection()
        conn.execute(
            "INSERT INTO vegetables (name, quantity) VALUES (?, ?)",
            (name, quantity)
        )
        conn.commit()
        conn.close()

        return redirect("/")
    
    return render_template("add.html")

if __name__ == "__main__":
    create_table()
    app.run(debug=True)