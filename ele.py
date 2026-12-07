import tkinter as tk
from tkinter import ttk


class Elevator(tk.Tk):
    FIRST_FLOOR = 1
    LAST_FLOOR = 5
    FLOOR_GAP = 64
    CABIN_HEIGHT = 44
    FRAME_MS = 16
    PIXELS_PER_FRAME = 4

    def __init__(self):
        super().__init__()
        self.title("엘리베이터 시뮬레이터")
        self.resizable(False, False)

        self.current_floor = 1
        self.direction = "IDLE"
        self.target_floor = None
        self.cabin_y = self.floor_y(self.current_floor)

        panel = ttk.Frame(self, padding=18)
        panel.pack()

        self.status = tk.StringVar(master=self, value="1층 · 대기")
        ttk.Label(
            panel, textvariable=self.status, font=("맑은 고딕", 15, "bold")
        ).pack(anchor="w", pady=(0, 10))

        self.shaft = tk.Canvas(
            panel, width=260, height=355,
            bg="#18232E", highlightthickness=0
        )
        self.shaft.pack()
        self.shaft.create_rectangle(
            78, 14, 190, 342, fill="#263849", outline="#53687A"
        )

        for floor in range(self.FIRST_FLOOR, self.LAST_FLOOR + 1):
            y = self.floor_y(floor)
            self.shaft.create_text(44, y, text=f"{floor}층", fill="#E0E8EF")
            self.shaft.create_line(
                78, y, 190, y, fill="#53687A", dash=(3, 3)
            )

        y = self.cabin_y
        half = self.CABIN_HEIGHT / 2
        self.shaft.create_rectangle(
            92, y - half, 176, y + half,
            fill="#36C9A3", outline="", tags="cabin"
        )
        self.cabin_label = self.shaft.create_text(
            134, y, text="1층", fill="#102C2C",
            font=("맑은 고딕", 12, "bold"), tags="cabin"
        )

        floor_bar = ttk.Frame(panel)
        floor_bar.pack(fill="x", pady=(12, 6))

        self.floor_buttons = {}
        for floor in range(self.FIRST_FLOOR, self.LAST_FLOOR + 1):
            button = ttk.Button(
                floor_bar, text=f"{floor}층", width=5,
                command=lambda target=floor: self.move_to(target)
            )
            button.pack(side="left", expand=True, fill="x", padx=2)
            self.floor_buttons[floor] = button

        direction_bar = ttk.Frame(panel)
        direction_bar.pack(fill="x")
        self.up_button = ttk.Button(direction_bar, text="▲ UP", command=self.up)
        self.down_button = ttk.Button(direction_bar, text="▼ DOWN", command=self.down)
        self.up_button.pack(side="left", expand=True, fill="x", padx=2)
        self.down_button.pack(side="left", expand=True, fill="x", padx=2)
        self.update_buttons()

    def floor_y(self, floor):
        """층 번호를 화면의 세로 좌표로 변환합니다."""
        return 306 - (floor - self.FIRST_FLOOR) * self.FLOOR_GAP

    def up(self):
        self.move_to(self.current_floor + 1)

    def down(self):
        self.move_to(self.current_floor - 1)

    def move_to(self, floor):
        """목표 층을 설정하고 이동을 시작합니다."""
        if self.target_floor is not None:
            return
        if not self.FIRST_FLOOR <= floor <= self.LAST_FLOOR:
            return
        if floor == self.current_floor:
            return

        self.target_floor = floor
        self.direction = "UP" if floor > self.current_floor else "DOWN"
        self.update_buttons()
        self.animate()

    def animate(self):
        """객실을 조금씩 움직이고 다음 프레임을 예약합니다."""
        destination_y = self.floor_y(self.target_floor)
        distance = destination_y - self.cabin_y
        step = max(-self.PIXELS_PER_FRAME, min(self.PIXELS_PER_FRAME, distance))

        self.shaft.move("cabin", 0, step)
        self.cabin_y += step

        for floor in range(self.FIRST_FLOOR, self.LAST_FLOOR + 1):
            if self.cabin_y == self.floor_y(floor):
                self.current_floor = floor
                self.shaft.itemconfigure(self.cabin_label, text=f"{floor}층")
                break

        if self.cabin_y == destination_y:
            self.direction = "IDLE"
            self.target_floor = None
            self.status.set(f"{self.current_floor}층 · 도착")
            self.update_buttons()
            return

        self.status.set(
            f"{self.current_floor}층 · {self.direction} · "
            f"{self.target_floor}층으로 이동 중"
        )
        self.after(self.FRAME_MS, self.animate)

    def update_buttons(self):
        """이동 중이거나 갈 수 없는 층의 버튼을 비활성화합니다."""
        moving = self.target_floor is not None

        for floor, button in self.floor_buttons.items():
            button.configure(
                state="disabled" if moving or floor == self.current_floor else "normal"
            )

        self.up_button.configure(
            state="disabled"
            if moving or self.current_floor == self.LAST_FLOOR
            else "normal"
        )
        self.down_button.configure(
            state="disabled"
            if moving or self.current_floor == self.FIRST_FLOOR
            else "normal"
        )


if __name__ == "__main__":
    Elevator().mainloop()