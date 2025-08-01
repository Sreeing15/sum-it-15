import tkinter as tk
from tkinter import messagebox, ttk

root = tk.Tk()
root.title("🧠 Magic Square Challenge")
root.configure(bg="#f0f4f7")
root.geometry("350x580")

# Instructions
instructions = (
    "🎯 Goal: Fill the grid using numbers 1-9\n"
    "so that each row, column, and diagonal\n"
    "adds up to 15 (Magic Square).\n\n"
    "✅ Click a number, then tap a box.\n"
    "⏳ You have 2 minutes.\n"
    "🔁 Use Reset to try again.\n"
    "🟢 Good luck!"
)
instructions_label = tk.Label(
    root,
    text=instructions,
    font=("Arial", 10),
    justify="left",
    bg="#f0f4f7",
    fg="#2d3748"
)
instructions_label.pack(pady=(10, 5))

# State variables
grid = [[None for _ in range(3)] for _ in range(3)]
buttons = []
number_buttons = []
used_numbers = set()
selected_number = [None]
time_left = [120]
timer_running = [True]
paused = [False]
score = [0]

def to_2d(square):
    return [square[i:i+3] for i in range(0, 9, 3)]

def is_magic(grid_values):
    target = 15
    for row in grid_values:
        if sum(row) != target:
            return False
    for col in range(3):
        if sum(grid_values[row][col] for row in range(3)) != target:
            return False
    if sum(grid_values[i][i] for i in range(3)) != target:
        return False
    if sum(grid_values[i][2 - i] for i in range(3)) != target:
        return False
    return True

def select_number(num):
    if not timer_running[0] or paused[0]:
        return
    if num in used_numbers:
        messagebox.showerror("Used", f"{num} is already used!")
        return
    selected_number[0] = num
    number_label.config(text=f"Selected: {num}")

def on_click(row, col):
    if not timer_running[0] or paused[0]:
        return
    num = selected_number[0]
    if not num:
        messagebox.showinfo("Pick a number", "Please select a number first.")
        return
    if buttons[row][col]["text"] != "":
        return
    buttons[row][col]["text"] = str(num)
    used_numbers.add(num)
    grid[row][col] = num
    selected_number[0] = None
    number_label.config(text="Selected: None")

    if len(used_numbers) == 9:
        if is_magic(grid):
            stop_timer()
            final_score = time_left[0] * 10
            score[0] = final_score
            for i in range(3):
                for j in range(3):
                    buttons[i][j].config(bg="#c6f6d5")
            messagebox.showinfo("🏆 You Win!", f"🎉 Magic Square Completed!\nScore: {final_score}")
        else:
            messagebox.showinfo("❌ Not Magic", "The square is not magic. Try again!")

def reset_game():
    used_numbers.clear()
    selected_number[0] = None
    number_label.config(text="Selected: None")
    for i in range(3):
        for j in range(3):
            grid[i][j] = None
            buttons[i][j]["text"] = ""
            buttons[i][j]["bg"] = "#e2e8f0"
    for btn in number_buttons:
        btn["state"] = "normal"
    time_left[0] = 120
    timer_running[0] = True
    paused[0] = False
    pause_btn.config(text="⏸️ Pause")
    update_timer()

def stop_timer():
    timer_running[0] = False
    number_label.config(text="Game Over")
    for btn in number_buttons:
        btn["state"] = "disabled"

def pause_resume():
    if not timer_running[0]:
        return
    if paused[0]:
        paused[0] = False
        pause_btn.config(text="⏸️ Pause")
        update_timer()
    else:
        paused[0] = True
        pause_btn.config(text="▶️ Resume")

def update_timer():
    if not timer_running[0] or paused[0]:
        return
    minutes = time_left[0] // 60
    seconds = time_left[0] % 60
    timer_label.config(text=f"⏱️ Time: {minutes:02}:{seconds:02}")
    time_bar["value"] = time_left[0]
    if time_left[0] > 0:
        time_left[0] -= 1
        root.after(1000, update_timer)
    else:
        stop_timer()
        messagebox.showinfo("⏳ Time's Up", "Time's up! Try again.")

# UI Setup
number_label = tk.Label(root, text="Selected: None", font=("Arial", 14), bg="#f0f4f7")
number_label.pack(pady=(10, 0))

timer_label = tk.Label(root, text="⏱️ Time: 02:00", font=("Arial", 14), fg="red", bg="#f0f4f7")
timer_label.pack()

time_bar = ttk.Progressbar(root, maximum=120, length=250)
time_bar.pack(pady=5)
time_bar["value"] = 120

# Grid Buttons
frame = tk.Frame(root, bg="#f0f4f7")
frame.pack(pady=10)
for i in range(3):
    row_buttons = []
    for j in range(3):
        btn = tk.Button(frame, text="", width=6, height=2,
                        font=("Arial", 18, "bold"),
                        bg="#e2e8f0", fg="#2d3748",
                        command=lambda r=i, c=j: on_click(r, c))
        btn.grid(row=i, column=j, padx=10, pady=10)
        row_buttons.append(btn)
    buttons.append(row_buttons)

# Number Buttons
num_frame = tk.Frame(root, bg="#f0f4f7")
num_frame.pack(pady=10)
for i in range(1, 10):
    btn = tk.Button(num_frame, text=str(i), width=4, height=1,
                    font=("Arial", 14),
                    command=lambda x=i: select_number(x))
    btn.grid(row=(i-1)//3, column=(i-1)%3, padx=5, pady=5)
    number_buttons.append(btn)

# Control Buttons
control_frame = tk.Frame(root, bg="#f0f4f7")
control_frame.pack(pady=10)

pause_btn = tk.Button(control_frame, text="⏸️ Pause", font=("Arial", 12), command=pause_resume)
pause_btn.grid(row=0, column=0, padx=10)

reset_btn = tk.Button(control_frame, text="🔁 Reset", font=("Arial", 12), command=reset_game)
reset_btn.grid(row=0, column=1, padx=10)

update_timer()
root.mainloop()
