import tkinter as tk
from tkinter import messagebox
from src.api import fetch_weather
from src.utils import save_weather, load_weather
import matplotlib.pyplot as plt
import pandas as pd 


class WeatherApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Weather Dashboard")
        self.root.geometry("560x560")
        self.root.resizable(False, False)
        self.root.configure(bg="#eef2f3")

        self.create_widgets()

    def create_widgets(self):
        # ===== HEADER =====
        tk.Label(
            self.root,
            text="🌤 Weather Dashboard",
            font=("Segoe UI", 20, "bold"),
            bg="#2c3e50",
            fg="white",
            pady=15
        ).pack(fill="x")

        # ===== SEARCH =====
        search_frame = tk.Frame(self.root, bg="#eef2f3", pady=15)
        search_frame.pack()

        tk.Label(search_frame, text="Enter City Name",
                 font=("Segoe UI", 11), bg="#eef2f3").pack()

        self.city_entry = tk.Entry(
            search_frame,
            font=("Segoe UI", 13),
            width=26,
            justify="center"
        )
        self.city_entry.pack(pady=5)
        self.city_entry.bind("<Return>", lambda e: self.get_weather())

        tk.Button(
            search_frame,
            text="Get Weather",
            font=("Segoe UI", 11, "bold"),
            bg="#3498db",
            fg="white",
            width=18,
            relief="flat",
            command=self.get_weather
        ).pack(pady=10)

        # ===== MAIN WEATHER CARD =====
        self.card = tk.Frame(self.root, bg="white", padx=20, pady=15)
        self.card.pack(padx=20, pady=10, fill="x")

        self.city_label = tk.Label(
            self.card, text="—",
            font=("Segoe UI", 14, "bold"),
            bg="white"
        )
        self.city_label.pack()

        self.temp_label = tk.Label(
            self.card,
            text="-- °C",
            font=("Segoe UI", 36, "bold"),
            fg="#e67e22",
            bg="white"
        )
        self.temp_label.pack(pady=5)

        self.condition_label = tk.Label(
            self.card,
            text="Condition: —",
            font=("Segoe UI", 12),
            bg="white",
            fg="#2c3e50"
        )
        self.condition_label.pack()

        # ===== DETAILS GRID =====
        details_frame = tk.Frame(self.root, bg="#eef2f3")
        details_frame.pack(pady=10)

        self.humidity_box = self.create_info_box(details_frame, "💧 Humidity", "-- %")
        self.wind_box = self.create_info_box(details_frame, "🌬 Wind", "-- m/s")
        self.pressure_box = self.create_info_box(details_frame, "🧭 Pressure", "-- hPa")

        self.humidity_box.grid(row=0, column=0, padx=8, pady=8)
        self.wind_box.grid(row=0, column=1, padx=8, pady=8)
        self.pressure_box.grid(row=0, column=2, padx=8, pady=8)

        # ===== BUTTON =====
        tk.Button(
            self.root,
            text="📈 Temperature History",
            font=("Segoe UI", 10),
            bg="#27ae60",
            fg="white",
            width=24,
            relief="flat",
            command=self.plot_history
        ).pack(pady=10)

        # ===== STATUS BAR =====
        self.status = tk.Label(
            self.root,
            text="Ready",
            font=("Segoe UI", 9),
            bg="#dfe6e9",
            anchor="w",
            padx=10
        )
        self.status.pack(side="bottom", fill="x")

    def create_info_box(self, parent, title, value):
        frame = tk.Frame(parent, bg="white", width=150, height=90)
        frame.pack_propagate(False)

        tk.Label(frame, text=title, font=("Segoe UI", 10, "bold"),
                 bg="white", fg="#34495e").pack(pady=(10, 0))

        label = tk.Label(frame, text=value, font=("Segoe UI", 14),
                         bg="white", fg="#2c3e50")
        label.pack()

        frame.value_label = label
        return frame

    def get_weather(self):
        city = self.city_entry.get().strip()
        if not city:
            messagebox.showwarning("Input Error", "Please enter a city name.")
            return

        self.status.config(text="Fetching weather data...")
        self.root.update_idletasks()

        try:
            data = fetch_weather(city)
            save_weather(data)

            self.city_label.config(text=data["city"])
            self.temp_label.config(text=f"{data['temperature']} °C")
            self.condition_label.config(text=f"☁ {data['description']}")

            self.humidity_box.value_label.config(text=f"{data['humidity']} %")
            self.wind_box.value_label.config(text=f"{data['wind_speed']} m/s")
            self.pressure_box.value_label.config(text=f"{data['pressure']} hPa")

            self.status.config(text="Weather updated successfully")

        except Exception as e:
            self.status.config(text="Error fetching data")
            messagebox.showerror("Error", str(e))

    def plot_history(self):
        df = load_weather()
        if df is None or df.empty:
            messagebox.showinfo("No Data", "No weather history available yet.")
            return

        # Convert Date column to datetime
        df["Date"] = pd.to_datetime(df["Date"])

        plt.figure(figsize=(8, 4))
        plt.plot(df["Date"], df["Temperature (°C)"], marker="o")

        plt.title("Temperature History")
        plt.xlabel("Date")
        plt.ylabel("Temperature (°C)")

        plt.gcf().autofmt_xdate()   # Auto-align dates
        plt.grid(True, linestyle="--", alpha=0.5)

        plt.tight_layout()
        plt.show()
    def run(self):
        self.root.mainloop()
