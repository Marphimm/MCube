import cv2


class Overlay:

    @staticmethod
    def draw_info(frame, fps, width, height, backend_name):

        lines = [
            f"FPS         : {int(fps)}",
            f"Resolution   : {width} x {height}",
            f"Backend     : {backend_name}",
            "Camera      : Connected",
        ]

        y = 35

        for line in lines:

            cv2.putText(
                frame,
                line,
                (20, y),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2,
            )

            y += 30

        return frame