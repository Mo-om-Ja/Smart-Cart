from picamera2 import Picamera2
import time

picam2 = Picamera2()
picam2.configure(picam2.create_preview_configuration())
picam2.start()

print("✅ Camera started")

while True:
    frame = picam2.capture_array()
    print("Frame captured:", frame.shape)
    time.sleep(1)
