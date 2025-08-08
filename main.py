import tkinter as tk
import random
from sorting_algorithms import bubble_sort
from ui_helpers import draw_bars

# Global array
array = []

# GUI setup
window = tk.Tk()
window.title("DSA Visualizer Tool - Bubble Sort Only")
window.maxsize(900, 600)
window.config(bg='black')

# Canvas for bars
canvas = tk.Canvas(window, width=800, height=400, bg='white')
canvas.pack(pady=20)

# Frame for controls
frame = tk.Frame(window, bg='gray')
frame.pack()

# Dropdown for algorithm selection (Bubble only)
algo_var = tk.StringVar()
algo_menu = tk.OptionMenu(frame, algo_var, "Bubble Sort")
algo_menu.grid(row=0, column=0, padx=10, pady=10)
algo_var.set("Bubble Sort")

# Speed Control Slider
speed_scale = tk.Scale(frame, from_=0.1, to=2.0, length=200, digits=2,
                       resolution=0.1, orient=tk.HORIZONTAL, label="Speed [s]")
speed_scale.grid(row=0, column=1, padx=10, pady=10)

# Status label
status_label = tk.Label(frame, text="", bg='gray', fg='white', font=("Arial", 10))
status_label.grid(row=1, column=0, columnspan=4)

# Shuffle button logic
def shuffle():
    global array
    array = [random.randint(10, 100) for _ in range(50)]
    draw_bars(canvas, array, ['gray'] * len(array))
    status_label.config(text="Array shuffled! Ready to sort.")

# Start sorting logic
def start_sort():
    global array
    speed = speed_scale.get()
    algo = algo_var.get()
    status_label.config(text="Sorting in progress...")

    # Disable buttons while sorting
    shuffle_btn.config(state="disabled")
    start_btn.config(state="disabled")

    if algo == "Bubble Sort":
        generator = bubble_sort(array)
        animate(generator, speed)

# Animate the sorting
def animate(generator, speed):
    try:
        array, i, j = next(generator)
        colors = ['green' if x == i or x == j else 'gray' for x in range(len(array))]
        draw_bars(canvas, array, colors)
        window.after(int(speed * 1000), lambda: animate(generator, speed))
    except StopIteration:
        draw_bars(canvas, array, ['green'] * len(array))
        status_label.config(text="Sorted! ✅")

        # Re-enable buttons after sort
        shuffle_btn.config(state="normal")
        start_btn.config(state="normal")

# Buttons
shuffle_btn = tk.Button(frame, text="Shuffle", command=shuffle)
shuffle_btn.grid(row=0, column=2, padx=10)

start_btn = tk.Button(frame, text="Start", command=start_sort)
start_btn.grid(row=0, column=3, padx=10)

# Initial array
shuffle()

# Start GUI loop
window.mainloop()
