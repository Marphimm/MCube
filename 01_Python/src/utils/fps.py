import time
from collections import deque


class FPSCounter:
    def __init__(self, average_over=30):
        self.previous_time = time.perf_counter()
        self.frame_times = deque(maxlen=average_over)

    def update(self):
        current_time = time.perf_counter()
        delta = current_time - self.previous_time
        self.previous_time = current_time

        if delta > 0:
            self.frame_times.append(1.0 / delta)

        if not self.frame_times:
            return 0.0

        return sum(self.frame_times) / len(self.frame_times)