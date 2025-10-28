from flask import Flask
import mysql.connector

app = Flask(__name__)

@app.route('/')
def hello_world():
    try:
        connection = mysql.connector.connect(
            host="db",
            user="root",
            password="rootpassword",
            database="testdb"
        )
        cursor = connection.cursor()
        cursor.execute("SELECT 'Hola mundo - Conexión exitosa con MySQL desde Flask!'")
        result = cursor.fetchone()
        return f"<h2>{result[0]}</h2>"
    except Exception as e:
        return f"<h2>Error al conectar con MySQL: {e}</h2>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
