import psycopg2
from flask import Flask, render_template, redirect, url_for  
from credentials import DB_USER, DB_PASSWORD
from flask import Flask
from flask_mqtt import Mqtt

app = Flask(__name__)

app.config['MQTT_BROKER_URL'] = ''
app.config['MQTT_BROKER_PORT'] = 
app.config['MQTT_REFRESH_TIME'] = 1.0
mqtt = Mqtt(app) 


def get_db_connection():
    conn = psycopg2.connect(
        host='',
        database='',
        user=DB_USER,
        password=DB_PASSWORD
    )
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    cur = conn.cursor()

    # Get the newest row from pewpew_start (replace 'received_at' with the correct column if needed)
    cur.execute("""
    SELECT topic, received_at, payload
    FROM (
        SELECT topic, received_at, payload
        FROM pewpew_start
        ORDER BY received_at DESC
        LIMIT 1
    ) AS last_message
    WHERE payload = 'start';
    """)
    pewpew_start = cur.fetchall()

    # Get the newest row from pewpew_time using received_at
    cur.execute("SELECT payload FROM pewpew_time ORDER BY received_at DESC LIMIT 1;")
    pewpew_time = cur.fetchall()

    # Get the newest row from pewpew_status (replace 'received_at' if needed)
    cur.execute("SELECT payload FROM pewpew_status ORDER BY received_at DESC LIMIT 1;")
    pewpew_status = cur.fetchall()

    # Get the newest row from pewpew_team1 (replace 'received_at' if needed)
    cur.execute("SELECT topic, payload FROM pewpew_team1 ORDER BY received_at DESC LIMIT 1;")
    pewpew_team1 = cur.fetchall()

    # Get the newest row from pewpew_team2 (replace 'received_at' if needed)
    cur.execute("SELECT topic, payload FROM pewpew_team2 ORDER BY received_at DESC LIMIT 1;")
    pewpew_team2 = cur.fetchall()

    cur.execute("""
    SELECT topic, received_at, payload
    FROM (
        SELECT topic, received_at, payload
        FROM pewpew_start
        ORDER BY received_at DESC
        LIMIT 1
    ) AS last_message
    WHERE payload = 'stop';
    """)
    pewpew_stop = cur.fetchall()

    cur.close()
    conn.close()
    return render_template(
        'index.html', 
        pewpew_start=pewpew_start,
        pewpew_time=pewpew_time,
        pewpew_status=pewpew_status,
        pewpew_team1=pewpew_team1,
        pewpew_team2=pewpew_team2,
        pewpew_stop=pewpew_start,
    )


@app.route('/start', methods=['POST'])
def start():
    mqtt.publish('pewpew/start', 'start')
    return redirect(url_for('index'))

@app.route('/stop', methods=['POST'])
def stop():
    mqtt.publish('pewpew/start', 'stop')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
