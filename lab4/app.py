from flask import Flask
import mysql.connector

app = Flask(__name__)

@app.route("/")
def hello():
    try:
        conn = mysql.connector.connect(host="db", user="root", password="1234")
        conn.close()
        db_status = "Connected to MySQL (host='db')!"
    except Exception as e:
        db_status = f"DB error: {e}"
    return f"<h1>Hello from my custom Flask Docker image by Oleksandra!</h1><p>{db_status}</p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
