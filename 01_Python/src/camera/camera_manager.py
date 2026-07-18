import cv2

from config.settings import (
    CAMERA_INDEX,
    CAMERA_BACKEND,
    FRAME_WIDTH,
    FRAME_HEIGHT,
)


class CameraManager:

    def __init__(self):

        self.cap = cv2.VideoCapture(
            CAMERA_INDEX,
            CAMERA_BACKEND,
        )

        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)

    def read(self):

        return self.cap.read()

    def release(self):

        self.cap.release()
    
    def get_resolution(self):
        width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        return width, height


    def get_backend_name(self):
        backend = self.cap.getBackendName()

        names = {
            "DSHOW": "DirectShow",
            "MSMF": "Media Foundation",
        }

        return names.get(backend, backend)