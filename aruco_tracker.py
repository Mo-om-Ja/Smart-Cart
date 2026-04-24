import cv2
import cv2.aruco as aruco
import numpy as np

class ArucoTracker:

    def __init__(self):
        self.dict = aruco.getPredefinedDictionary(aruco.DICT_7X7_50)
        self.params = aruco.DetectorParameters()
        
        self.params.cornerRefinementMethod = aruco.CORNER_REFINE_SUBPIX
        self.params.adaptiveThreshConstant = 3
        self.params.minMarkerPerimeterRate = 0.01
        self.params.maxMarkerPerimeterRate = 4.0
        self.params.errorCorrectionRate = 0.5
        self.params.minOtsuStdDev = 5.0

        self.last_position = None
        self.missed_frames = 0

    def detect(self, frame):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
        gray = clahe.apply(gray)

        frame_enhanced = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)

        corners, ids, _ = aruco.detectMarkers(
            frame_enhanced,
            self.dict,
            parameters=self.params
        )

        if ids is None:
            self.missed_frames += 1
            if self.missed_frames < 3 and self.last_position is not None:
                return self.last_position
            return None

        self.missed_frames = 0
        c = corners[0][0]
        center_x = int(c[:, 0].mean())
        self.last_position = center_x

        return center_x