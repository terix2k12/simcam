# Rui Santos & Sara Santos - Random Nerd Tutorials
# Complete project details at https://RandomNerdTutorials.com/set-up-usb-camera-opencv-raspberry-pi/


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
import cv2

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