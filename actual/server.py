mport time
import json

from flask import Flask, Response, render_template

from picam import PiCameraWrapper

app = Flask(__name__)
camera = PiCameraWrapper()

# aMic = SimonMic()

isMonitoring = False
isDetecting = True

@app.route('/video_feed')
def video_feed():
    return Response(camera.generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')


@app.route('/')
def home():
    return render_template('audio.html')


@app.route('/audio_feed')
def audio_feed():
    response = Response(data, mimetype="audio/wav")
    response.headers.add("Access-Control-Allow-Origin", "*")
    return response


@app.route('/stop_video')
def stop_video_feed():
    global isMonitoring

    camera.stop_camera()

    return { "stopped": True }


@app.route('/start_video')
def start_video_feed():
    global isMonitoring

    camera.start_camera()

    isMonitoring = True
    return { "isMonitoring": isMonitoring }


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
        # "rms": aMic.rms,
        # "decibels": aMic.decibels,
        "detection": aMic.rms > 8000,
    }
    # response = Response(json.dump(rdata), mimetype="application/json")
    # response.headers.add("Access-Control-Allow-Origin", "*")
    return rdata

if __name__ == "__main__":
    print("starting server")
    aMic.start()
    aMic.start_stream()

    data = aMic.generate_audio_stream()
    # TODO restart on exception... ?

    app.run(host='0.0.0.0', port=80)
