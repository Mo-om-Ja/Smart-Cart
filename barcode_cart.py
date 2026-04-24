import cv2
from pyzbar.pyzbar import decode

class BarcodeReader:
    def __init__(self, camera_index=0):
        self.cap = cv2.VideoCapture(camera_index)

    def read(self):
        ret, frame = self.cap.read()
        if not ret:
            return None

        barcodes = decode(frame)

        for barcode in barcodes:
            data = barcode.data.decode('utf-8')
            return data

        return None

    def release(self):
        self.cap.release()
        cv2.destroyAllWindows()