import tkinter as tk

def draw_bars(canvas, array, colors):
    canvas.delete("all")
    c_height = 400
    c_width = 800
    bar_width = c_width / len(array)
    max_val = max(array)

    for i, val in enumerate(array):
        x0 = i * bar_width
        y0 = c_height - (val / max_val) * 350
        x1 = (i + 1) * bar_width
        y1 = c_height

        canvas.create_rectangle(x0, y0, x1, y1, fill=colors[i])
        canvas.create_text(x0 + 2, y0, anchor=tk.SW, text=str(val), font=("Arial", 8))

    canvas.update_idletasks()
