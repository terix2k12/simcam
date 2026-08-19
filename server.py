import json
import time

from flask import Flask, Response, render_template

# from simcam import generate_frames
from mic import SimonMic

app = Flask(__name__)

aMic = SimonMic()

isMonitoring = False
isDetecting = True

# @app.route('/video')
# def video():
#     return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/')
def home():
    return render_template('audio.html')

@app.route('/audio')
def audio_feed():
    response = Response(data, mimetype="audio/wav")
    response.headers.add("Access-Control-Allow-Origin", "*")
    return response

@app.route('/stop_monitoring')
def stop_monitor_feed():
    global isMonitoring
    isMonitoring = False
    return { "isMonitoring": isMonitoring }

@app.route('/start_monitoring')
def start_monitor_feed():
    global isMonitoring
    isMonitoring = True
    return { "isMonitoring": isMonitoring }

@app.route('/monitoring')
def monitor_feed():
    # global isMonitoring
    # print(data)
    # rms, decibels, detection = aMic.analyze_audio(data)
    rdata = {
        "monitoring": isMonitoring,
        "detection": aMic.rms > 700,
        "tick": time.time()
    }
    return rdata

if __name__ == "__main__":
    print("starting server")
    aMic.start()
    aMic.start_stream()

    data = aMic.generate_audio_stream()
    # TODO restart on exception... ?

    app.run(host='0.0.0.0', port=5000)
