# CRITICAL: These two lines must be at the absolute top of the file!
# They convert standard python blocking actions into cooperative cloud greenlets.
import eventlet
eventlet.monkey_patch()

import os
from flask import Flask, render_template
from flask_socketio import SocketIO, emit

app = Flask(__name__)
# Enable explicit websocket parameters for reverse proxy routing architectures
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
    # Hugging Face defaults internally to port 7860
    port = int(os.environ.get('PORT', 7860))
    socketio.run(app, host='0.0.0.0', port=port, debug=False)
