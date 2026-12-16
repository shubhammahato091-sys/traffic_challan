import tkinter as tk
from tkinter import messagebox
import pandas as pd
from datetime import datetime

window = tk.Tk()

window.title("Traffic Challan & Speed Challan System")
window.geometry("500x450")

def generate_challan():
    vehicle = vehicle_entry.get()
    speed = int(speed_entry.get())
    speed_limit = int(speed_limit_entry.get())
    signal_jumped = signal_entry.get()

    vehicles = pd.read_csv("vehicles.csv")

    result = vehicles[vehicles["Vehicle_No"] == vehicle]

    if result.empty:
        messagebox.showerror("Error", "Vehicle Not Registered")
        return

    if speed > speed_limit:
        fine = 1000
    else:
        fine = 0

    if signal_jumped.lower() == "yes":
        fine += 500

    #---Moved OUTSIDE the if-block (de-indented)---------------------
        date = datetime.now().strftime("%d-%m-%Y")

        new_data = pd.DataFrame({
            "Vehicle_No": [vehicle],
            "Speed": [speed],
            "Speed_Limit": [speed_limit],
            "Fine": [fine],
            "Signal_Jump": [signal_jumped],
            "Date": [date]
        })

        new_data.to_csv("challan.csv",
                        mode="a",
                        header=False,
                        index=False)
        
        messagebox.showinfo("Success",
                            f"Challan Generated!\nFine = Rs. {fine}")

tk.Label(window, text="Vehicle Number").pack()

vehicle_entry = tk.Entry(window)
vehicle_entry.pack()

tk.Label(window, text="Vehicle Speed").pack()

speed_entry = tk.Entry(window)
speed_entry.pack()

tk.Label(window, text="Speed Limit").pack()

speed_limit_entry = tk.Entry(window)
speed_limit_entry.pack()

tk.Label(window, text="Signal Jump (Yes/No)").pack()

signal_entry = tk.Entry(window)
signal_entry.pack()

button = tk.Button(
    window,
    text="Generate Challan?",
    command=generate_challan
)

button.pack(pady=20)

window.mainloop()