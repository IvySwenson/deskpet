import tkinter as tk
import subprocess

caffeinate = subprocess.Popen(["caffeinate", "-di"])

root = tk.Tk()
root.overrideredirect(True)
root.attributes('-topmost', True)
root.attributes('-transparent', True)
root.attributes('-alpha', 0.5)
root.config(bg='systemTransparent')

CELL = 7
W, H = 20, 18

# 0=透明 1=橙 2=深橙 3=粉鼻 4=白眼 5=黑瞳
# 尾巴在右边4列，往上弯
FRAME1 = [
    "10000000000000010000",  # 耳朵
    "11000000000000110000",
    "11100000000001110000",
    "11111111111111110000",
    "11111111111111110000",
    "11441111114411110000",  # 眼
    "11551111115511110000",  # 瞳
    "11111133111111110000",  # 鼻
    "11111333311111110000",
    "11111111111111110000",
    "11111111111111110000",
    "01222222222222100011",  # 身体  尾巴顶
    "01111111111111100111",
    "01111111111111101110",
    "01100000001111011100",  # 腿+尾巴
    "01110000000110111000",
    "00110000000011110000",
    "00010000000001000000",
]

FRAME2 = [
    "10000000000000010000",
    "11000000000000110000",
    "11100000000001110000",
    "11111111111111110000",
    "11111111111111110000",
    "11441111114411110000",
    "11551111115511110000",
    "11111133111111110000",
    "11111333311111110000",
    "11111111111111110000",
    "11111111111111110000",
    "01222222222222100001",  # 尾巴摆动
    "01111111111111100011",
    "01111111111111100111",
    "01110000001111001110",
    "00110000000111011100",
    "00010000000011110000",
    "00000000000001000000",
]

COLORS = {
    '0': None,
    '1': '#F4A430',
    '2': '#C47820',
    '3': '#FFB6C1',
    '4': '#FFFFFF',
    '5': '#222222',
}

canvas = tk.Canvas(root, width=W*CELL, height=H*CELL, bg='systemTransparent', highlightthickness=0)
canvas.pack()

screen_w = root.winfo_screenwidth()
screen_h = root.winfo_screenheight()
x = 0
y = screen_h - H*CELL - 60
direction = 1
speed = 3
frame_idx = 0
frame_timer = 0

def draw_frame(frame_data):
    canvas.delete('all')
    for row_i, row in enumerate(frame_data):
        for col_i, cell in enumerate(row):
            color = COLORS.get(cell)
            if color:
                canvas.create_rectangle(
                    col_i*CELL, row_i*CELL,
                    col_i*CELL+CELL, row_i*CELL+CELL,
                    fill=color, outline=color
                )

frames = [FRAME1, FRAME2]

def update():
    global x, direction, frame_idx, frame_timer

    x += speed * direction
    if x > screen_w - W*CELL:
        direction = -1
    if x < 0:
        direction = 1

    frame_timer += 1
    if frame_timer > 8:
        frame_idx = (frame_idx + 1) % 2
        frame_timer = 0

    root.geometry(f'+{x}+{y}')

    current = frames[frame_idx]
    if direction == -1:
        current = [row[::-1] for row in current]

    draw_frame(current)
    root.after(33, update)

def quit_app(event):
    caffeinate.terminate()
    root.destroy()

root.bind('<Escape>', quit_app)
root.bind('<Button-3>', quit_app)

update()
root.mainloop()
