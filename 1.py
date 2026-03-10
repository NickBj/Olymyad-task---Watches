import time
from math import *
from IPython.display import clear_output

BLACK = '\u26AB'  # ⚫
WHITE = '\u26AA'  # ◯

#visual
class Clock:
    def __init__(self, size: int, time_start: str, time_stop: str):
        self.size = size
        self.radius = (size - 1) // 2
        self.center = (self.radius, self.radius)
        self.minute_len = self.radius - 4
        self.hour_len = self.radius - 8
        #--------------------------------
        start_h, start_m = map(int, time_start.split(':'))
        stop_h, stop_m = map(int, time_stop.split(':'))

        self.start_abs_minutes = start_h * 60 + start_m
        self.stop_abs_minutes = stop_h * 60 + stop_m
        if self.stop_abs_minutes < self.start_abs_minutes:
            self.stop_abs_minutes += 24 * 60
        self.current_abs_minutes = self.start_abs_minutes

        minutes_past_midnight = self.current_abs_minutes % (24 * 60)
        self.hour = minutes_past_midnight // 60
        self.minute = minutes_past_midnight % 60

    def _get_canvas(self):
        return [[WHITE] * self.size for _ in range(self.size)]
    def _draw_pixel(self, canvas, x, y, color=BLACK):
        x, y = round(x), round(y)
        if 0 <= y < self.size and 0 <= x < self.size:
            canvas[y][x] = color
    def _draw_line(self, canvas, x1, y1, x2, y2, color=BLACK):
        dx = x2 - x1
        dy = y2 - y1

        steps = max(abs(dx), abs(dy))
        if steps == 0:
            self._draw_pixel(canvas, x1, y1, color)
            return
        x_inc = dx / steps
        y_inc = dy / steps
        x, y = x1, y1
        for _ in range(int(steps) + 1):
            self._draw_pixel(canvas, x, y, color)
            x += x_inc
            y += y_inc

    def _get_hand_coords(self, angle_deg, length):
        standard_angle_deg = 90 - angle_deg
        phi_rad = standard_angle_deg * pi / 180

        cx, cy = self.center
        end_x = cx + length * cos(phi_rad)
        end_y = cy - length * sin(phi_rad)

        return cx, cy, end_x, end_y

    def _draw_hands(self, canvas):
        minutes_in_12_hour_cycle = self.current_abs_minutes % (12 * 60)

        #min
        minute_angle = self.minute * 6
        cx, cy, mx, my = self._get_hand_coords(minute_angle, self.minute_len)
        self._draw_line(canvas, cx, cy, mx, my)
        #-------------

        #hour
        hour_angle = (minutes_in_12_hour_cycle / 720) * 360
        cx, cy, hx, hy = self._get_hand_coords(hour_angle, self.hour_len)
        self._draw_line(canvas, cx, cy, hx, hy)
        self._draw_pixel(canvas, hx + 1, hy)
        self._draw_pixel(canvas, hx, hy + 1)
        #--------------
        self._draw_pixel(canvas, hx - 1, hy)
        self._draw_pixel(canvas, cx, cy, BLACK)

    def _draw_face(self, canvas):
        cx, cy = self.center
        for r in range(self.size):
            for c in range(self.size):
                dx = c - cx
                dy = r - cy
                dist_sq = dx*dx + dy*dy

                r_sq = self.radius**2
                if r_sq - 2 <= dist_sq <= r_sq + 4:
                     self._draw_pixel(canvas, c, r, BLACK)

                if dist_sq >= (self.radius - 2)**2 and dist_sq <= (self.radius - 1)**2:

                    angle_rad = atan2(-(r - cy), c - cx)
                    angle_deg = angle_rad * 180 / pi
                    clock_angle = (90 - angle_deg) % 360
                    if abs(clock_angle % 30) < 1.5:
                        self._draw_pixel(canvas, c, r, BLACK)

    def _draw_frame(self):
        clear_output(wait=True)
        canvas = self._get_canvas()
        self._draw_face(canvas)
        self._draw_hands(canvas)
        output = []
        for row in canvas:
            output.append("".join(row))
        print(f"Time: {self.hour:02d}:{self.minute:02d}")
        print("\n".join(output))

    def _increment_time(self):
        self.current_abs_minutes += 1
        minutes_past_midnight = self.current_abs_minutes % (24 * 60)
        self.hour = minutes_past_midnight // 60
        self.minute = minutes_past_midnight % 60
    def _is_stop_time(self):
        return self.current_abs_minutes >= self.stop_abs_minutes
    def start(self):
        self._draw_frame()
        while not self._is_stop_time():
            time.sleep(1)
            self._increment_time()
            self._draw_frame()
        time.sleep(1)
        clear_output(wait=True)
        self._draw_frame()
        print("The simulation is complete")

clock = Clock(size=27, time_start='02:00', time_stop='03:00')
clock.start()