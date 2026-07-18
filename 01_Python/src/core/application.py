from camera.camera_manager import CameraManager
from ui.overlay import Overlay
from utils.fps import FPSCounter
from infrastructure.logger import Logger
from config.settings import (
    WINDOW_NAME,
    DISPLAY_MIRROR,
)

import cv2


class Application:
    """
    Main application lifecycle manager.
    Responsible for initialization,
    main loop,
    and shutdown.
    """

    def __init__(self):

        self.camera = None
        self.fps_counter = None
        self.mirror = DISPLAY_MIRROR

    def initialize(self):

        self.camera = CameraManager()
        self.fps_counter = FPSCounter()

    def run(self):

        self.initialize()

        while True:

            success, frame = self.camera.read()

            if not success:
                print("Camera read failed.")
                break

            if not self.mirror:
                frame = cv2.flip(frame, 1)

            fps = self.fps_counter.update()

            width, height = self.camera.get_resolution()

            backend = self.camera.get_backend_name()

            Overlay.draw_info(
                frame,
                fps,
                width,
                height,
                backend,
            )

            cv2.imshow(WINDOW_NAME, frame)

            key = cv2.waitKey(1) & 0xFF

            if key == ord("m"):
                self.mirror = not self.mirror

            elif key == ord("q"):
                break

        self.shutdown()

    def shutdown(self):

        self.camera.release()

        cv2.destroyAllWindows()