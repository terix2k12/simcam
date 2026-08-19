# python

import io
from threading import Condition

from picamera2 import Picamera2
from picamera2.encoders import JpegEncoder
from picamera2.outputs import FileOutput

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

        if picam2 is None:
            print("Initialising PiCam")
        else
            print("PiCam already initialised")
            return False

        self.picam2 = Picamera2()
        self.picam2.configure(picam2.create_video_configuration(main={"size": (640, 480)}))

        self.output = StreamingOutput()
        self.picam2.start_recording(JpegEncoder(), FileOutput(output))

        return True


    def stop_camera(self):

        if self.picam2 is None:
            print("PiCam already stopped")
        else:
            print("Stopping Picam")
            self.picam2.stop_recording()
            self.output.close()
            self.output = None
            return True
