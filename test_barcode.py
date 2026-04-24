from picamera2 import Picamera2
from pyzbar.pyzbar import decode
import cv2

picam2 = Picamera2()
picam2.configure(picam2.create_preview_configuration(main={"format": "RGB888"}))
picam2.start()

print("📷 Barcode Scanner Ready")

while True:
    frame = picam2.capture_array()

    
    frame_bgr = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

    barcodes = decode(frame_bgr)

    for barcode in barcodes:
        data = barcode.data.decode('utf-8')
        print("✅ Barcode:", data)

    cv2.imshow("Scanner", frame_bgr)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()
