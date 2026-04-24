from picamera2 import Picamera2
import cv2

CAMERA_WIDTH = 640
CAMERA_HEIGHT = 480
CAMERA_FPS = 30

class CameraManager:
    def __init__(self):
        self.picam2 = Picamera2()
        config = self.picam2.create_preview_configuration(
            main={"size": (CAMERA_WIDTH, CAMERA_HEIGHT)}
        )
        self.picam2.configure(config)
        self.picam2.set_controls({"FrameRate": CAMERA_FPS})
        self.picam2.start()

    def get_frame(self):
        frame = self.picam2.capture_array()

        if frame is None:
            raise RuntimeError("Failed to capture frame from camera")

        if len(frame.shape) == 3 and frame.shape[2] == 4:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)

        return frame

    def release(self):
        self.picam2.stop()
        self.picam2.close()