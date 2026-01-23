import tkinter as tk
from tkinter import messagebox, ttk
from src.api import fetch_weather, get_forecast
from src.utils import (
    save_weather, load_weather, save_location_history, 
    load_location_history, get_weather_stats, get_city_history
)
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import pandas as pd
from datetime import datetime
import threading
import json


class WeatherApp:
    """
    Complete Weather Dashboard Application with multi-tab interface.
    
    Features:
    - Real-time weather data from OpenWeatherMap API
    - Multi-city search with history tracking
    - Automatic updates every 5 minutes
    - Temperature history visualization
    - Weather statistics analysis
    - Data export functionality
    """
    
    def __init__(self):
        """Initialize the Weather Application."""
        self.root = tk.Tk()
        self.root.title("🌤 Weather Calculator Dashboard")
        self.root.geometry("950x800")
        self.root.resizable(True, True)
        self.root.configure(bg="#ecf0f1")
        
        # Application state variables
        self.current_weather = None
        self.update_thread = None
        self.auto_update = False
        self.update_interval = 300  # 5 minutes
        
        # Setup application
        self.setup_styles()
        self.create_menu_bar()
        
        # Create notebook (tabs) for different pages
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=5, pady=5)
        
        # Create tab frames
        self.dashboard_frame = ttk.Frame(self.notebook)
        self.info_frame = ttk.Frame(self.notebook)
        self.history_frame = ttk.Frame(self.notebook)
        self.stats_frame = ttk.Frame(self.notebook)
        
        # Add tabs to notebook
        self.notebook.add(self.dashboard_frame, text="📊 Dashboard")
        self.notebook.add(self.info_frame, text="ℹ️ Information")
        self.notebook.add(self.history_frame, text="📈 History")
        self.notebook.add(self.stats_frame, text="📋 Statistics")
        
        # Setup each tab
        self.create_dashboard_tab()
        self.create_info_tab()
        self.create_history_tab()
        self.create_stats_tab()
        
        # Create status bar
        self.create_status_bar()
        
        # Handle window close event
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

    def setup_styles(self):
        """Configure ttk themed style."""
        style = ttk.Style()
        style.theme_use('clam')
        
    def create_menu_bar(self):
        """Create application menu bar with File, Options, and Help menus."""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Exit", command=self.on_closing)
        
        # Options menu
        options_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Options", menu=options_menu)
        options_menu.add_command(label="Clear History", command=self.clear_all_history)
        options_menu.add_command(label="Export Data", command=self.export_data)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self.show_about)
    
    # ==================== DASHBOARD TAB ====================
    def create_dashboard_tab(self):
        """Create the main weather dashboard with search and display."""
        # Header section
        header = tk.Frame(self.dashboard_frame, bg="#2c3e50", height=80)
        header.pack(fill="x", side="top")
        header.pack_propagate(False)
        
        tk.Label(
            header,
            text="🌤 Weather Dashboard",
            font=("Segoe UI", 18, "bold"),
            bg="#2c3e50",
            fg="white"
        ).pack(pady=15)
        
        # Search section
        search_frame = tk.Frame(self.dashboard_frame, bg="#ecf0f1")
        search_frame.pack(fill="x", padx=15, pady=10)
        
        tk.Label(search_frame, text="📍 Enter City Name:",
                font=("Segoe UI", 11, "bold"), bg="#ecf0f1").pack(anchor="w", padx=5)
        
        input_row = tk.Frame(search_frame, bg="#ecf0f1")
        input_row.pack(fill="x", pady=5, padx=5)
        
        self.city_entry = tk.Entry(
            input_row,
            font=("Segoe UI", 12),
            width=35,
            bd=2,
            relief="solid"
        )
        self.city_entry.pack(side="left", fill="x", expand=True, padx=(0, 5))
        self.city_entry.bind("<Return>", lambda e: self.get_weather())
        
        tk.Button(
            input_row,
            text="🔍 Search",
            font=("Segoe UI", 10, "bold"),
            bg="#3498db",
            fg="white",
            relief="flat",
            command=self.get_weather,
            padx=15
        ).pack(side="left")
        
        # Recent cities section
        recent_label = tk.Label(search_frame, text="Recent Cities:",
                font=("Segoe UI", 10), bg="#ecf0f1", fg="#2c3e50")
        recent_label.pack(anchor="w", padx=5, pady=(10, 5))
        
        self.recent_frame = tk.Frame(search_frame, bg="#ecf0f1")
        self.recent_frame.pack(fill="x", padx=5, pady=5)
        
        self.update_recent_cities()
        
        # Main weather card
        self.card = tk.Frame(self.dashboard_frame, bg="white", relief="ridge", bd=2)
        self.card.pack(padx=15, pady=10, fill="both", expand=True)
        
        # City and temperature display
        city_frame = tk.Frame(self.card, bg="white")
        city_frame.pack(fill="x", padx=20, pady=15)
        
        self.city_label = tk.Label(
            city_frame, text="—",
            font=("Segoe UI", 16, "bold"),
            bg="white", fg="#2c3e50"
        )
        self.city_label.pack(anchor="w")
        
        self.temp_label = tk.Label(
            city_frame,
            text="-- °C",
            font=("Segoe UI", 48, "bold"),
            fg="#e67e22",
            bg="white"
        )
        self.temp_label.pack(anchor="w", pady=5)
        
        self.condition_label = tk.Label(
            city_frame,
            text="Condition: —",
            font=("Segoe UI", 12),
            bg="white",
            fg="#2c3e50"
        )
        self.condition_label.pack(anchor="w")
        
        self.feels_label = tk.Label(
            city_frame,
            text="Feels like: -- °C",
            font=("Segoe UI", 11),
            bg="white",
            fg="#7f8c8d"
        )
        self.feels_label.pack(anchor="w", pady=5)
        
        # Separator line
        ttk.Separator(self.card, orient="horizontal").pack(fill="x", padx=20, pady=10)
        
        # Weather details grid (6 information boxes)
        details_frame = tk.Frame(self.card, bg="white")
        details_frame.pack(fill="x", padx=15, pady=10)
        
        self.humidity_box = self.create_info_box(details_frame, "💧 Humidity", "-- %")
        self.wind_box = self.create_info_box(details_frame, "🌬 Wind Speed", "-- m/s")
        self.pressure_box = self.create_info_box(details_frame, "🧭 Pressure", "-- hPa")
        
        self.humidity_box.grid(row=0, column=0, padx=8, pady=8, sticky="nsew")
        self.wind_box.grid(row=0, column=1, padx=8, pady=8, sticky="nsew")
        self.pressure_box.grid(row=0, column=2, padx=8, pady=8, sticky="nsew")
        
        # Additional details
        self.visibility_box = self.create_info_box(details_frame, "👁 Visibility", "-- km")
        self.cloud_box = self.create_info_box(details_frame, "☁ Cloud Cover", "-- %")
        self.updated_box = self.create_info_box(details_frame, "🕐 Updated", "-- --")
        
        self.visibility_box.grid(row=1, column=0, padx=8, pady=8, sticky="nsew")
        self.cloud_box.grid(row=1, column=1, padx=8, pady=8, sticky="nsew")
        self.updated_box.grid(row=1, column=2, padx=8, pady=8, sticky="nsew")
        
        # Configure grid column weights
        for i in range(3):
            details_frame.grid_columnconfigure(i, weight=1)
        
        # Action buttons
        button_frame = tk.Frame(self.card, bg="white")
        button_frame.pack(fill="x", padx=15, pady=15)
        
        tk.Button(
            button_frame,
            text="📈 View History",
            font=("Segoe UI", 10),
            bg="#27ae60",
            fg="white",
            relief="flat",
            command=self.switch_to_history
        ).pack(side="left", padx=5)
        
        tk.Button(
            button_frame,
            text="📊 View Statistics",
            font=("Segoe UI", 10),
            bg="#9b59b6",
            fg="white",
            relief="flat",
            command=self.switch_to_stats
        ).pack(side="left", padx=5)
        
        tk.Button(
            button_frame,
            text="🔄 Auto-Update",
            font=("Segoe UI", 10),
            bg="#e74c3c",
            fg="white",
            relief="flat",
            command=self.toggle_auto_update
        ).pack(side="left", padx=5)
        self.auto_btn = button_frame.winfo_children()[-1]
    
    # ==================== INFORMATION TAB ====================
    def create_info_tab(self):
        """Create detailed information page with scrollable text."""
        # Header
        header = tk.Frame(self.info_frame, bg="#2c3e50", height=70)
        header.pack(fill="x", side="top")
        header.pack_propagate(False)
        
        tk.Label(
            header,
            text="📊 Detailed Weather Information",
            font=("Segoe UI", 16, "bold"),
            bg="#2c3e50",
            fg="white"
        ).pack(pady=15)
        
        # Content area
        content_frame = tk.Frame(self.info_frame, bg="white")
        content_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        self.info_text = tk.Text(
            content_frame,
            font=("Consolas", 10),
            bg="white",
            fg="#2c3e50",
            relief="ridge",
            bd=2,
            wrap="word"
        )
        self.info_text.pack(fill="both", expand=True)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(self.info_text, command=self.info_text.yview)
        self.info_text.config(yscrollcommand=scrollbar.set)
        
        self.info_text.insert("1.0", "Select a city from the Dashboard tab to view detailed information here.")
        self.info_text.config(state="disabled")
    
    # ==================== HISTORY TAB ====================
    def create_history_tab(self):
        """Create history chart page with visualization."""
        # Header
        header = tk.Frame(self.history_frame, bg="#2c3e50", height=70)
        header.pack(fill="x", side="top")
        header.pack_propagate(False)
        
        tk.Label(
            header,
            text="📈 Temperature History Chart",
            font=("Segoe UI", 16, "bold"),
            bg="#2c3e50",
            fg="white"
        ).pack(pady=15)
        
        # Control frame
        control_frame = tk.Frame(self.history_frame, bg="#ecf0f1")
        control_frame.pack(fill="x", padx=10, pady=10)
        
        tk.Button(
            control_frame,
            text="Refresh Chart",
            font=("Segoe UI", 10),
            bg="#3498db",
            fg="white",
            relief="flat",
            command=self.refresh_history_chart
        ).pack(side="left", padx=5)
        
        tk.Button(
            control_frame,
            text="Clear All Data",
            font=("Segoe UI", 10),
            bg="#e74c3c",
            fg="white",
            relief="flat",
            command=self.confirm_clear_history
        ).pack(side="left", padx=5)
        
        # Chart frame
        self.chart_frame = tk.Frame(self.history_frame, bg="white", relief="ridge", bd=2)
        self.chart_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        self.chart_label = tk.Label(
            self.chart_frame,
            text="Chart will appear here after you record weather data",
            font=("Segoe UI", 11),
            bg="white",
            fg="#7f8c8d"
        )
        self.chart_label.pack(pady=50)
    
    # ==================== STATISTICS TAB ====================
    def create_stats_tab(self):
        """Create statistics page with data analysis."""
        # Header
        header = tk.Frame(self.stats_frame, bg="#2c3e50", height=70)
        header.pack(fill="x", side="top")
        header.pack_propagate(False)
        
        tk.Label(
            header,
            text="📋 Weather Statistics",
            font=("Segoe UI", 16, "bold"),
            bg="#2c3e50",
            fg="white"
        ).pack(pady=15)
        
        # Control frame
        control_frame = tk.Frame(self.stats_frame, bg="#ecf0f1")
        control_frame.pack(fill="x", padx=10, pady=10)
        
        tk.Label(control_frame, text="City:",
                font=("Segoe UI", 10), bg="#ecf0f1").pack(side="left", padx=5)
        
        self.stats_entry = tk.Entry(
            control_frame,
            font=("Segoe UI", 10),
            width=20,
            bd=2,
            relief="solid"
        )
        self.stats_entry.pack(side="left", padx=5)
        
        tk.Button(
            control_frame,
            text="Calculate Stats",
            font=("Segoe UI", 10),
            bg="#3498db",
            fg="white",
            relief="flat",
            command=self.show_statistics
        ).pack(side="left", padx=5)
        
        # Stats content area
        self.stats_frame_content = tk.Frame(self.stats_frame, bg="white", relief="ridge", bd=2)
        self.stats_frame_content.pack(fill="both", expand=True, padx=10, pady=10)
        
        self.stats_text = tk.Label(
            self.stats_frame_content,
            text="Enter a city name and click 'Calculate Stats' to view statistics",
            font=("Segoe UI", 11),
            bg="white",
            fg="#7f8c8d",
            justify="left",
            wraplength=600
        )
        self.stats_text.pack(pady=50)
    
    # ==================== STATUS BAR ====================
    def create_status_bar(self):
        """Create status bar at bottom of window."""
        self.status = tk.Label(
            self.root,
            text="✓ Ready",
            font=("Segoe UI", 9),
            bg="#bdc3c7",
            fg="#2c3e50",
            anchor="w",
            padx=10,
            pady=5
        )
        self.status.pack(side="bottom", fill="x")
    
    # ==================== HELPER METHODS ====================
    def create_info_box(self, parent, title, value):
        """Create an information display box with title and value."""
        frame = tk.Frame(parent, bg="white", relief="solid", bd=1)
        
        tk.Label(frame, text=title, font=("Segoe UI", 9, "bold"),
                 bg="white", fg="#34495e").pack(pady=(8, 2))
        
        label = tk.Label(frame, text=value, font=("Segoe UI", 13, "bold"),
                         bg="white", fg="#2c3e50")
        label.pack(pady=5)
        
        frame.value_label = label
        return frame
    
    def update_recent_cities(self):
        """Update recent cities display from history."""
        # Clear old buttons
        for widget in self.recent_frame.winfo_children():
            widget.destroy()
        
        history = load_location_history()
        
        if not history:
            tk.Label(self.recent_frame, text="No recent cities",
                    font=("Segoe UI", 9), bg="#ecf0f1", fg="#7f8c8d").pack(side="left", padx=2)
            return
        
        for city in history[:5]:
            btn = tk.Button(
                self.recent_frame,
                text=f"📍 {city}",
                font=("Segoe UI", 9),
                bg="#95a5a6",
                fg="white",
                relief="flat",
                command=lambda c=city: self.search_city(c),
                padx=10
            )
            btn.pack(side="left", padx=2, pady=2)
    
    def search_city(self, city):
        """Search for a city by name."""
        self.city_entry.delete(0, tk.END)
        self.city_entry.insert(0, city)
        self.get_weather()
    
    def get_weather(self):
        """Fetch and display weather data from OpenWeatherMap API."""
        city = self.city_entry.get().strip()
        if not city:
            messagebox.showwarning("Input Error", "Please enter a city name.")
            return
        
        self.status.config(text="🔄 Fetching weather data...")
        self.root.update_idletasks()
        
        try:
            data = fetch_weather(city)
            self.current_weather = data
            
            # Save to history and CSV
            save_weather(data)
            save_location_history(city)
            
            # Update dashboard
            self.city_label.config(text=f"{data['city']}, {data['country']}")
            self.temp_label.config(text=f"{data['temperature']}°C")
            self.condition_label.config(text=f"☁️ {data['description']}")
            self.feels_label.config(text=f"Feels like: {data['feels_like']}°C")
            
            # Update detail boxes
            self.humidity_box.value_label.config(text=f"{data['humidity']}%")
            self.wind_box.value_label.config(text=f"{data['wind_speed']} m/s")
            self.pressure_box.value_label.config(text=f"{data['pressure']} hPa")
            self.visibility_box.value_label.config(text=f"{data['visibility']:.1f} km")
            self.cloud_box.value_label.config(text=f"{data['cloud_coverage']}%")
            time_str = data['timestamp'].split()[1]
            self.updated_box.value_label.config(text=time_str)
            
            # Update information tab with detailed data
            info_text = f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    DETAILED WEATHER INFORMATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📍 LOCATION
  City: {data['city']}
  Country: {data['country']}
  Coordinates: ({data['latitude']:.2f}°, {data['longitude']:.2f}°)

🌡️  TEMPERATURE
  Current: {data['temperature']}°C
  Feels Like: {data['feels_like']}°C
  Condition: {data['description']}

💧 HUMIDITY & PRECIPITATION
  Humidity: {data['humidity']}%

🌬️  WIND CONDITIONS
  Wind Speed: {data['wind_speed']} m/s
  Wind Gust: {data['wind_gust']} m/s

🧭 PRESSURE & VISIBILITY
  Pressure: {data['pressure']} hPa
  Visibility: {data['visibility']:.1f} km
  Cloud Coverage: {data['cloud_coverage']}%

🌅 SUN TIMES
  Sunrise: {data['sunrise']}
  Sunset: {data['sunset']}

🕐 UPDATE INFORMATION
  Last Updated: {data['timestamp']}
  Data Source: OpenWeatherMap API

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
            """
            
            self.info_text.config(state="normal")
            self.info_text.delete("1.0", tk.END)
            self.info_text.insert("1.0", info_text)
            self.info_text.config(state="disabled")
            
            # Update recent cities
            self.update_recent_cities()
            
            self.status.config(text=f"✓ Weather updated for {data['city']} | {data['timestamp']}")
            
        except Exception as e:
            self.status.config(text="✗ Error fetching data")
            messagebox.showerror("Weather Fetch Error", f"Failed to get weather data:\n\n{str(e)}")
    
    def toggle_auto_update(self):
        """Toggle automatic weather updates every 5 minutes."""
        if not self.current_weather:
            messagebox.showwarning("No Data", "Search for a city first before enabling auto-update!")
            return
        
        self.auto_update = not self.auto_update
        
        if self.auto_update:
            self.auto_btn.config(text="🔄 Auto-Update (ON)", bg="#27ae60")
            self.status.config(text="✓ Auto-update enabled (every 5 minutes)")
            self.start_auto_update()
        else:
            self.auto_btn.config(text="🔄 Auto-Update (OFF)", bg="#e74c3c")
            self.status.config(text="✓ Auto-update disabled")
    
    def start_auto_update(self):
        """Start automatic update thread."""
        if self.auto_update:
            self.update_thread = threading.Thread(target=self.auto_update_worker, daemon=True)
            self.update_thread.start()
    
    def auto_update_worker(self):
        """Worker thread for auto-updating weather."""
        import time
        while self.auto_update:
            time.sleep(self.update_interval)
            if self.auto_update and self.current_weather:
                self.root.after(0, self.get_weather)
    
    def refresh_history_chart(self):
        """Refresh the temperature history chart."""
        df = load_weather()
        if df is None or df.empty:
            messagebox.showinfo("No Data", "No weather history available yet. Search for cities to record data.")
            return
        
        self.display_history_chart(df)
    
    def display_history_chart(self, df):
        """Display temperature history chart using matplotlib."""
        # Clear previous widgets
        for widget in self.chart_frame.winfo_children():
            widget.destroy()
        
        try:
            # Convert date column
            df["Date"] = pd.to_datetime(df["Date"])
            
            # Create figure
            fig, ax = plt.subplots(figsize=(8, 4), dpi=100)
            ax.plot(df["Date"], df["Temperature (°C)"], marker="o", linewidth=2.5, 
                   markersize=5, color="#e67e22", label="Temperature")
            
            ax.set_title("Temperature History", fontsize=13, fontweight="bold", color="#2c3e50")
            ax.set_xlabel("Date", fontsize=10, color="#2c3e50")
            ax.set_ylabel("Temperature (°C)", fontsize=10, color="#2c3e50")
            ax.grid(True, linestyle="--", alpha=0.3)
            ax.legend(loc="best")
            
            fig.autofmt_xdate()
            plt.tight_layout()
            
            # Embed in tkinter
            canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill="both", expand=True)
            
            self.status.config(text=f"✓ Chart displayed with {len(df)} records")
            
        except Exception as e:
            self.chart_label.config(text=f"Error displaying chart: {str(e)}")
    
    def show_statistics(self):
        """Display weather statistics for a city."""
        city = self.stats_entry.get().strip()
        
        if not city:
            messagebox.showwarning("Input Error", "Please enter a city name.")
            return
        
        stats = get_weather_stats(city)
        
        if stats is None:
            messagebox.showinfo("No Data", f"No weather history found for '{city}'.\n\nSearch for this city first to record data.")
            return
        
        stats_display = f"""
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
    WEATHER STATISTICS FOR {city.upper()}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 GENERAL
  Total Records: {stats['total_records']}

🌡️  TEMPERATURE STATISTICS
  Average: {stats['avg_temp']:.1f}°C
  Maximum: {stats['max_temp']:.1f}°C
  Minimum: {stats['min_temp']:.1f}°C
  Range: {stats['max_temp'] - stats['min_temp']:.1f}°C

💧 HUMIDITY STATISTICS
  Average: {stats['avg_humidity']:.1f}%

🌬️  WIND STATISTICS
  Average Speed: {stats['avg_wind']:.1f} m/s

🧭 PRESSURE STATISTICS
  Average: {stats['avg_pressure']:.0f} hPa

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
        """
        
        self.stats_text.config(text=stats_display)
        self.status.config(text=f"✓ Statistics calculated for {city} ({stats['total_records']} records)")
    
    def switch_to_history(self):
        """Switch to history tab and refresh chart."""
        self.notebook.select(2)
        self.refresh_history_chart()
    
    def switch_to_stats(self):
        """Switch to statistics tab."""
        self.notebook.select(3)
    
    def clear_all_history(self):
        """Clear all weather history from CSV file."""
        if messagebox.askyesno("Confirm", "Are you sure you want to delete all weather history? This cannot be undone."):
            try:
                import os
                if os.path.exists("data/weather_log.csv"):
                    os.remove("data/weather_log.csv")
                messagebox.showinfo("Success", "All weather history has been cleared.")
                self.status.config(text="✓ Weather history cleared")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to clear history: {str(e)}")
    
    def confirm_clear_history(self):
        """Confirm before clearing history."""
        self.clear_all_history()
    
    def export_data(self):
        """Export weather data to CSV file."""
        df = load_weather()
        if df is None or df.empty:
            messagebox.showinfo("No Data", "No weather data to export.")
            return
        
        try:
            filename = f"weather_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
            df.to_csv(filename, index=False)
            messagebox.showinfo("Success", f"Data exported to: {filename}")
            self.status.config(text=f"✓ Data exported to {filename}")
        except Exception as e:
            messagebox.showerror("Export Error", f"Failed to export data: {str(e)}")
    
    def show_about(self):
        """Show about dialog with application information."""
        about_text = """
🌤 Weather Calculator Dashboard v1.0

A comprehensive weather application that provides:
• Real-time weather data from OpenWeatherMap API
• Multi-city search with quick access history
• Automatic weather updates every 5 minutes
• Detailed weather information display
• Temperature history charts
• Weather statistics analysis
• Data export functionality
• Complete weather history tracking

Developed as a Python GUI Application
Using Tkinter, Pandas, and Matplotlib

Made with ❤️ for Weather Enthusiasts
        """
        messagebox.showinfo("About Weather Calculator", about_text)
    
    def on_closing(self):
        """Handle window closing event."""
        self.auto_update = False
        if self.update_thread:
            self.update_thread.join(timeout=1)
        self.root.destroy()
    
    def run(self):
        """Start the application main loop."""
        self.root.mainloop()
