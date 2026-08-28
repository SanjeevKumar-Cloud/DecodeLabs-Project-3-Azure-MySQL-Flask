from flask import Flask, render_template
import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

DB_CONFIG = {
    "host": os.getenv("MYSQL_HOST"),
    "user": os.getenv("MYSQL_USER"),
    "password": os.getenv("MYSQL_PASSWORD"),
    "database": os.getenv("MYSQL_DATABASE"),
    "port": 3306
}


@app.route("/")
def home():
    connection = mysql.connector.connect(**DB_CONFIG)

    cursor = connection.cursor(dictionary=True)
    cursor.execute("SELECT * FROM interns")

    interns = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("index.html", interns=interns)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
