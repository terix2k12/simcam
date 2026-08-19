# Rui Santos & Sara Santos - Random Nerd Tutorials
# Complete project details at https://RandomNerdTutorials.com/set-up-usb-camera-opencv-raspberry-pi/

import cv2

# video_capture = cv2.VideoCapture(0)

# while True:
#     result, video_frame = video_capture.read()  # read frames from the video
#     if result is False:
#         break  # terminate the loop if the frame is not read successfully

#     cv2.imshow(
#         "USB Camera Test", video_frame
#     )

#     if cv2.waitKey(1) & 0xFF == ord("q"):
#         break

# video_capture.release()
# cv2.destroyAllWindows()

# https://randomnerdtutorials.com/set-up-usb-camera-opencv-raspberry-pi/

# python3-opencv
# python3-flask
# python3-pyaudio
# v4l2-ctl --list-devices
# dmesg | grep webcam .... nothing
# https://www.raspberrypi.com/documentation/computers/camera_software.html#use-a-usb-webcam

# sudo apt-get install libasound-dev portaudio19-dev libportaudio2 libportaudiocpp0

import numpy as np
import pyaudio
from flask import Flask, Response, render_template

app = Flask(__name__)
camera = cv2.VideoCapture(0)

def generate_frames():
    first_frame = None
    while True:
        success, frame = camera.read()
        if not success:
            break
        else:

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            gray = cv2.GaussianBlur(gray, (21, 21), 0)

            if first_frame is None:
                first_frame = gray
                continue

            frame_diff = cv2.absdiff(first_frame, gray)
            thresh = cv2.threshold(frame_diff, 25, 255, cv2.THRESH_BINARY)[1]
            thresh = cv2.dilate(thresh, None, iterations=2)

            contours, _ = cv2.findContours(thresh.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            for contour in contours:

                if cv2.contourArea(contour) < 500:
                    continue

                (x, y, w, h) = cv2.boundingRect(contour)
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)


            ret, buffer = cv2.imencode('.jpg', frame)
            frame = buffer.tobytes()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

CHUNK = 1024
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 44100

audio = pyaudio.PyAudio()
stream = audio.open(format=FORMAT, channels=CHANNELS, rate=RATE, input=True, frames_per_buffer=CHUNK)

def generate_audio_stream():
    # WAV header for browser playback, sent once
    def wav_header():
        datasize = 2000*10**6
        return (
            b'RIFF'
            + (datasize + 36).to_bytes(4, 'little')
            + b'WAVEfmt '
            + (16).to_bytes(4, 'little')   # size of fmt chunk
            + (1).to_bytes(2, 'little')    # format (PCM)
            + CHANNELS.to_bytes(2, 'little')
            + RATE.to_bytes(4, 'little')
            + (RATE * CHANNELS * 2).to_bytes(4, 'little')
            + (CHANNELS * 2).to_bytes(2, 'little')
            + (16).to_bytes(2, 'little')   # bits per sample
            + b'data'
            + (datasize).to_bytes(4, 'little')
        )
    first = True
    while True:
        data = stream.read(CHUNK)
        if first:
            yield wav_header() + data
            first = False
        else:
            yield data

@app.route('/video')
def video():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/')
def home():
    return render_template('audio.html')

@app.route('/audio')
def audio_feed():
    return Response(generate_audio_stream(), mimetype="audio/wav")

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
