from flask import Flask, render_template
from flask_socketio import SocketIO
from scapy.all import sniff
from datetime import datetime

app = Flask(__name__)
socketio = SocketIO(app)

def packet_callback(packet):
    try:
        src = packet[0][1].src if hasattr(packet[0][1], 'src') else "Unknown"
        dst = packet[0][1].dst if hasattr(packet[0][1], 'dst') else "Unknown"
        proto = packet.proto if hasattr(packet, 'proto') else "N/A"
        length = len(packet)

        packet_data = {
            'time': datetime.now().strftime("%H:%M:%S"),
            'src': src,
            'dst': dst,
            'protocol': proto,
            'length': length
        }
        socketio.emit('new_packet', packet_data)
    except Exception as e:
        print("Error:", e)

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    socketio.start_background_task(sniff, prn=packet_callback, store=False)
    socketio.run(app, host='0.0.0.0', port=5000)
