# python

import io
from threading import Condition

from picamera2 import Picamera2
from picamera2.encoders import JpegEncoder
from picamera2.outputs import FileOutput

WIDTH =  640 # 640/1024
HEIGHT = 480 # 480/768

# https://datasheets.raspberrypi.com/camera/picamera2-manual.pdf

class StreamingOutput(io.BufferedIOBase):
    def __init__(self):
        self.frame = None
        self.condition = Condition()

    def write(self, buf):
        with self.condition:
            self.frame = buf
            self.condition.notify_all()

class PiCameraWrapper():

    picam2 = None
    output = None

    # def start_camera(resolution=(1920,1080), framerate=30):
    def start_camera(self):

        if self.picam2 is None:
            print("Initialising PiCam")
        else:
            print("PiCam already initialised")
            return False

        self.picam2 = Picamera2()
        self.picam2.configure(self.picam2.create_video_configuration(main={"size": (WIDTH, HEIGHT)}))

        self.output = StreamingOutput()
        self.picam2.start_recording(JpegEncoder(), FileOutput(self.output))

        return True


    def stop_camera(self):

        if self.picam2 is None:
            print("PiCam already stopped")
        else:
            print("Stopping Picam")
            self.picam2.stop_recording()
            self.output.close()
            self.output = None
            self.picam2 = None


    def generate_frames(self):

        if self.picam2 is None:
            print("camera not exists")
            return None

        try:
            while True:
                print("starting loop")
            # print(camera)
                if self.picam2:
                    with self.output.condition:
                        self.output.condition.wait()
                        frame = self.output.frame
                    yield (b'--frame\r\n'
                           b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

        except Exception as e:
            print("exception generate frame ")
            print(e)
        finally:
            print("finally generate frame")
