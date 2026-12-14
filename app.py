
from flask import Flask, send_file, render_template
import mariadb

app = Flask(__name__)

def get_db_connection():
    return mariadb.connect(
        host="10.2.1.34",
        user="bon",
        password="passord",
        database="database",
    )


@app.route('/')
def index():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT nedlastinger FROM spill WHERE id = 1")
    result = cursor.fetchone()

    nedlastinger = result[0] if result else 0

    cursor.close()
    conn.close()

    return render_template(
        'index.html',
        nedlastinger=nedlastinger
    )


@app.route('/download')
def download():

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE spill
        SET nedlastinger = nedlastinger + 1
        WHERE id = 1
    """)

    conn.commit()

    cursor.close()
    conn.close()

    path = 'New Game Project.exe'
    return send_file(path, as_attachment=True)

@app.route("/image")
def serve_image():
    message = "Image Route"
    return render_template('image.html', message=message)
    
if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True)
