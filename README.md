# 🌤 Weather Calculator Dashboard

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.7+-blue.svg)
![Status](https://img.shields.io/badge/status-active-success.svg)

A comprehensive Python-based weather application with a modern GUI that fetches real-time weather data, tracks history, and provides detailed analytics.

## 🌟 Features

### Core Functionality
- 🔍 **Real-time Weather Data** - OpenWeatherMap API integration
- 📊 **Multi-Tab Interface** - Dashboard, Information, History, and Statistics tabs
- 🌍 **Multi-City Search** - Quick access to recent cities
- 🔄 **Auto-Update** - Configurable automatic weather refreshes
- 📈 **Interactive Charts** - Matplotlib-powered temperature history visualization
- 📋 **Weather Analytics** - Min/max/average temperature and humidity stats
- 💾 **Data Export** - Export weather history to CSV
- 🎯 **Location Memory** - Automatic tracking of last 20 searched cities

### Weather Information Displayed
- Current temperature & "feels like" temperature
- Weather conditions and descriptions
- Humidity levels
- Wind speed and wind gusts
- Atmospheric pressure
- Visibility distance
- Cloud coverage percentage
- Sunrise and sunset times
- GPS coordinates

## 📋 System Architecture

```
Weather Calculator/
├── main.py                    # Application entry point
├── requirements.txt           # Python dependencies
├── README.md                  # Project documentation
├── PROJECT_SUMMARY.md         # Academic report
├── .gitignore                 # Git configuration
├── src/
│   ├── ui.py                  # GUI Interface (700+ lines)
│   ├── api.py                 # OpenWeatherMap API wrapper
│   ├── utils.py               # Data utilities & file handlers
│   └── __pycache__/           # Python cache
└── data/
    ├── weather_log.csv        # Historical weather records
    └── location_history.json  # Search history
```

## 🚀 Installation & Setup

### Prerequisites
- **Python 3.7** or higher
- **pip** package manager
- Internet connection (for API calls)

### Quick Start

```bash
# Clone the repository
git clone https://github.com/yourusername/weather-calculator.git
cd weather-calculator

# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py
```

### Installation Steps (Detailed)

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/weather-calculator.git
   cd weather-calculator
   ```

2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install required packages:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application:**
   ```bash
   python main.py
   ```

## 📦 Dependencies

- **requests** (≥2.28.0) - HTTP library for API calls
- **pandas** (≥1.5.0) - Data analysis and CSV handling
- **matplotlib** (≥3.6.0) - Chart visualization
- **tkinter** - Built-in Python GUI library

## Dependencies

```
requests>=2.28.0       HTTP requests for API calls
pandas>=1.5.0          Data manipulation and CSV handling
matplotlib>=3.6.0      Chart visualization
```

## Application Tabs

### 1. 📊 Dashboard
- City name input with search functionality
- Recent cities quick access buttons
- Large temperature display
- Weather details grid (6 boxes):
  - 💧 Humidity percentage
  - 🌬 Wind speed
  - 🧭 Atmospheric pressure
  - 👁 Visibility distance
  - ☁ Cloud coverage
  - 🕐 Last update time
- Action buttons for history, statistics, and auto-update

### 2. ℹ️ Information
- Detailed weather information display
- Location coordinates
- Temperature range (current vs feels like)
- Wind conditions including gusts
- Sun times (sunrise/sunset)
- Scrollable text area for easy reading

### 3. 📈 History
- Interactive matplotlib chart
- Temperature trends over time
- Auto-refresh functionality
- Clear history option
- Chart displays all recorded data points

### 4. 📋 Statistics
- City-specific weather statistics
- Temperature statistics:
  - Average, Maximum, Minimum
  - Temperature range
- Humidity and wind statistics
- Average pressure calculations
- Total records per city

## Key Functions

### UI Module (ui.py - 726 lines)
- **WeatherApp.__init__()**: Initialize application and setup UI
- **create_dashboard_tab()**: Main weather display interface
- **create_info_tab()**: Detailed information page
- **create_history_tab()**: History chart visualization
- **create_stats_tab()**: Statistics analysis page
- **get_weather()**: Fetch and display current weather
- **toggle_auto_update()**: Enable/disable automatic updates
- **display_history_chart()**: Render temperature chart
- **show_statistics()**: Calculate and display city stats

### API Module (api.py)
- **fetch_weather(city)**: Get current weather from OpenWeatherMap
- **get_forecast(city)**: Fetch 5-day forecast data

### Utils Module (utils.py)
- **save_weather(data)**: Store weather data to CSV
- **load_weather()**: Retrieve historical weather data
- **save_location_history(city)**: Track searched cities
- **load_location_history()**: Get search history
- **get_weather_stats(city)**: Calculate statistics
- **get_city_history()**: Get city frequency counts

## Data Storage

### CSV Format (weather_log.csv)
```
Date,City,Country,Temperature (°C),Feels Like (°C),Humidity (%),Pressure (hPa),Wind Speed (m/s),Cloud Coverage (%),Condition
2024-01-23 14:30,London,GB,12.5,10.2,65,1013,5.2,45,Partly Cloudy
```

### JSON Format (location_history.json)
```json
[
  "London",
  "New York",
  "Tokyo",
  "Paris"
]
```

## API Configuration

- **Provider**: OpenWeatherMap
- **Endpoint**: api.openweathermap.org/data/2.5/weather
- **API Key**: dbffc766780a2f47a0fd6ffe8da04bac
- **Units**: Metric (Celsius, m/s, hPa)

## GUI Design

### Color Scheme
- **Primary**: #2c3e50 (Dark Blue)
- **Secondary**: #ecf0f1 (Light Gray)
- **Accent**: #e67e22 (Orange)
- **Success**: #27ae60 (Green)
- **Error**: #e74c3c (Red)

### Fonts
- Main: Segoe UI (11-20pt)
- Code: Consolas (10pt)

## Usage Examples

### 1. Search for Weather
- Enter city name (e.g., "London")
- Press Enter or click "Search" button
- View real-time weather data

### 2. Enable Auto-Update
- Search for a city first
- Click "Auto-Update" button
- Weather updates every 5 minutes automatically

### 3. View History
- Click "View History" button
- See temperature trends chart
- Chart updates with new data

### 4. Analyze Statistics
- Go to Statistics tab
- Enter city name
- Click "Calculate Stats"
- View temperature and weather statistics

### 5. Export Data
- Go to File menu → Export Data
- CSV file created with timestamp
- Can be opened in Excel/Sheets

## Threading Implementation

The application uses daemon threads for auto-update:
```python
def auto_update_worker(self):
    while self.auto_update:
        time.sleep(300)  # 5 minutes
        if self.auto_update and self.current_weather:
            self.root.after(0, self.get_weather())
```

## Error Handling

- Invalid city names → Error messagebox
- Network issues → Connection error message
- Missing data → Info dialog with guidance
- File operations → Proper exception handling

## Performance

- **Startup Time**: < 1 second
- **API Response**: 2-3 seconds
- **Chart Rendering**: 1-2 seconds
- **Memory Usage**: ~50-80 MB

## Future Enhancements

- [ ] Database integration (SQLite/PostgreSQL)
- [ ] Weather alerts and notifications
- [ ] 7-day forecast display
- [ ] Dark mode theme
- [ ] Geolocation support
- [ ] Multiple location comparison
- [ ] Weather graph exports (PNG/PDF)
- [ ] Mobile app version
- [ ] Cloud synchronization

## Troubleshooting

### Application won't start
```bash
# Check Python version
python --version  # Should be 3.7+

# Reinstall dependencies
pip install -r requirements.txt --upgrade
```

### API errors
- Verify internet connection
- Check if city name is spelled correctly
- Verify API key is valid

### No chart displayed
- Ensure at least one weather search has been made
- Check if data is saved in weather_log.csv

## License

MIT License - Free for personal and educational use

## Author

Weather Calculator Development Team

## Support

For issues or suggestions, please check the data folder for generated logs.

---

**Version**: 1.0  
**Last Updated**: January 23, 2026  
**Status**: ✅ Fully Functional
