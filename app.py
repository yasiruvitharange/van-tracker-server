import os
from flask import Flask, render_template
from flask_socketio import SocketIO, emit

app = Flask(__name__)
# Allow cross-origin connection so your Pi can stream data securely from any cellular IP
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='eventlet')

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('pi_gps_update')
def handle_gps(data):
    emit('ui_map_update', data, broadcast=True)

@socketio.on('pi_attendance_trigger')
def handle_attendance(data):
    emit('ui_attendance_update', data, broadcast=True)

@socketio.on('pi_watchdog_tick')
def handle_watchdog(data):
    emit('ui_watchdog_update', data, broadcast=True)

if __name__ == '__main__':
    # Cloud environments inject their preferred port via environment variables
    port = int(os.environ.get('PORT', 5000))
    socketio.run(app, host='0.0.0.0', port=port, debug=False)