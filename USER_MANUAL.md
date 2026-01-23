# 🌤 Weather Calculator Dashboard - User Manual

**Version:** 1.0  
**Last Updated:** January 23, 2026  
**Application:** Weather Calculator Dashboard  
**Repository:** https://github.com/Tobi232/Weather-Calculator

---

## 📑 Table of Contents

1. [Getting Started](#getting-started)
2. [Installation](#installation)
3. [Application Interface](#application-interface)
4. [Dashboard Tab](#dashboard-tab)
5. [Information Tab](#information-tab)
6. [History Tab](#history-tab)
7. [Statistics Tab](#statistics-tab)
8. [Menu Options](#menu-options)
9. [Tips & Tricks](#tips--tricks)
10. [Troubleshooting](#troubleshooting)
11. [FAQ](#faq)

---

## 🚀 Getting Started

### System Requirements
- **Operating System:** Windows, macOS, or Linux
- **Python Version:** 3.7 or higher
- **RAM:** 512 MB minimum
- **Disk Space:** 100 MB
- **Internet Connection:** Required (for live weather data)

### What This Application Does
The Weather Calculator Dashboard is a desktop application that:
- Fetches real-time weather data for any city worldwide
- Displays detailed weather information
- Tracks weather history over time
- Provides weather statistics and analysis
- Visualizes temperature trends in interactive charts
- Saves your search history

---

## 📥 Installation

### Step 1: Download the Application

**Option A: Clone from GitHub**
```
https://github.com/Tobi232/Weather-Calculator
```

**Option B: Download as ZIP**
- Visit the GitHub repository
- Click "Code" → "Download ZIP"
- Extract to your desired location

### Step 2: Install Python

Ensure Python 3.7+ is installed:
```bash
python --version
```

### Step 3: Install Dependencies

Open Command Prompt/Terminal in the project folder:
```bash
pip install -r requirements.txt
```

This installs:
- requests (for API calls)
- pandas (for data handling)
- matplotlib (for charts)

### Step 4: Run the Application

```bash
python main.py
```

The application window will open in a few seconds.

---

## 🖥️ Application Interface

### Main Window

The application has a clean, organized interface with:
- **Top Section:** Application title and tabs
- **Tab Bar:** 4 main tabs (Dashboard, Information, History, Statistics)
- **Content Area:** Tab-specific content
- **Status Bar:** Real-time feedback and updates

### Color Scheme
- **Dark Header:** #2c3e50 (Slate blue)
- **Light Background:** #ecf0f1 (Light gray)
- **Information Boxes:** White with borders
- **Accent Colors:** Blue (#3498db), Green (#27ae60), Orange (#e67e22)

### Window Controls
- **Minimize:** Click the minimize button (top-right)
- **Maximize:** Click the maximize button
- **Close:** Click the X button (closes the application)
- **Resize:** Drag the window edges to resize

---

## 📊 Dashboard Tab

**This is the main screen you see when you open the application.**

### Features

#### 1. **City Search Section**
At the top of the Dashboard:

**Enter City Name:**
- Click the text field
- Type a city name (e.g., "New York", "London", "Tokyo")
- Press ENTER or click the "🔍 Search" button
- Wait for weather data to load

**Valid City Names:**
- Single cities: "Paris", "Tokyo", "Sydney"
- Cities with spaces: "New York", "Los Angeles"
- International cities work too!

#### 2. **Recent Cities**
Below the search box:
- Shows your last 5 searched cities
- Click any recent city button for instant weather
- Automatically updated when you search
- Helps you quickly switch between cities

#### 3. **Main Weather Display**
The large white card in the center displays:

**City Name & Country**
- Shows the city and country code
- Updates when you search

**Large Temperature Display**
- Shows current temperature in Celsius (°C)
- Large, easy-to-read font
- Updates in real-time

**Weather Condition**
- Description (e.g., "Cloudy", "Rainy", "Sunny")
- Includes emoji for visual reference

**Feels Like Temperature**
- Actual temperature can feel different due to wind/humidity
- Helps you understand how the weather actually feels

#### 4. **Weather Details Grid**
Six information boxes showing:

**Top Row:**
- 💧 **Humidity (%)** - Water vapor in air (0-100%)
- 🌬️ **Wind Speed (m/s)** - How fast wind is blowing
- 🧭 **Pressure (hPa)** - Atmospheric pressure

**Bottom Row:**
- 👁️ **Visibility (km)** - How far you can see
- ☁️ **Cloud Cover (%)** - Percentage of sky covered by clouds
- 🕐 **Updated** - Last update time (HH:MM format)

#### 5. **Action Buttons**

**📈 View History**
- Click to see temperature history charts
- Automatically switches to the History tab
- Shows trends over time

**📊 View Statistics**
- Click to calculate weather statistics
- Switches to Statistics tab
- Shows min/max/average values

**🔄 Auto-Update**
- Button toggles red (OFF) and green (ON)
- When ON: Updates weather every 5 minutes
- Useful for continuous weather monitoring

#### 6. **Status Bar**
Bottom of the window shows:
- ✓ Messages on successful updates
- ✗ Error messages if something fails
- Current operation status
- Timestamp of last update

### How to Use the Dashboard

**Basic Weather Search:**
1. Click in the "Enter City Name" field
2. Type a city name
3. Press ENTER or click "🔍 Search"
4. Wait for weather data to appear
5. View all information in the weather card

**Quick City Switch:**
1. Click any button in the "Recent Cities" section
2. Weather data updates instantly

**Enable Auto-Update:**
1. First search for any city
2. Click "🔄 Auto-Update" button
3. Button turns green with "(ON)"
4. Weather updates automatically every 5 minutes
5. Click again to disable

**View Charts:**
1. Click "📈 View History"
2. History tab opens with temperature chart
3. Requires at least one weather record

**View Statistics:**
1. Click "📊 View Statistics"
2. Statistics tab opens
3. Enter city name and click "Calculate Stats"

---

## ℹ️ Information Tab

**Detailed weather information for the selected city.**

### What's Displayed

#### Location Information
- **City:** Name of the city
- **Country:** Country code and name
- **Coordinates:** Exact GPS latitude and longitude

#### Temperature Information
- **Current:** Current temperature in °C
- **Feels Like:** How temperature actually feels
- **Condition:** Weather description

#### Humidity & Precipitation
- **Humidity:** Water vapor percentage

#### Wind Conditions
- **Wind Speed:** Current wind speed in m/s
- **Wind Gust:** Maximum wind gust speed

#### Pressure & Visibility
- **Pressure:** Atmospheric pressure in hPa
- **Visibility:** How far you can see in km
- **Cloud Coverage:** Sky coverage percentage

#### Sun Times
- **Sunrise:** Time sun rises today
- **Sunset:** Time sun sets today

#### Update Information
- **Last Updated:** Timestamp of data
- **Data Source:** Shows OpenWeatherMap API

### How to Use

1. **Search for a city** in the Dashboard tab
2. **Click the Information tab**
3. **View all detailed information**
4. **Scroll** if information extends beyond screen
5. **Search another city** to update information

### Information Layout
- Clean, formatted text display
- Easy to read with icons
- Organized sections
- Scrollable if needed

---

## 📈 History Tab

**View temperature trends over time with interactive charts.**

### Features

#### Temperature History Chart
- **X-Axis:** Date and time of measurements
- **Y-Axis:** Temperature in °C
- **Line Plot:** Shows temperature trend
- **Markers:** Individual data points

#### Chart Controls

**Refresh Chart Button**
- Updates chart with latest data
- Use after recording new weather
- Shows all historical records

**Clear All Data Button**
- ⚠️ **Warning:** Deletes all weather history!
- Confirmation required before deletion
- Cannot be undone

#### Chart Information
- Shows number of records displayed
- Time range of data
- Temperature variations

### How to Use the History Tab

**View Your Temperature History:**
1. Click the "History" tab
2. Chart displays automatically
3. View temperature trends over time

**Record More Data:**
1. Go to Dashboard tab
2. Search for cities (this records data)
3. Return to History tab
4. Click "Refresh Chart"
5. Chart updates with new data

**Interpret the Chart:**
- **Upward line:** Temperature is increasing
- **Downward line:** Temperature is decreasing
- **Flat line:** Stable temperature
- **Steep angle:** Rapid temperature change

**Clear History:**
1. Click "Clear All Data" button
2. Confirm the action
3. All historical records deleted
4. Chart becomes empty

### Requirements
- Must have at least 1 weather record
- Records are created by searching cities
- More data = better trend visualization

---

## 📋 Statistics Tab

**Analyze weather data with statistical calculations.**

### Statistical Metrics

For any city with recorded data:

**Temperature Statistics**
- **Average:** Mean temperature
- **Maximum:** Highest recorded temperature
- **Minimum:** Lowest recorded temperature
- **Range:** Difference between max and min

**Humidity Statistics**
- **Average:** Mean humidity percentage

**Wind Statistics**
- **Average Speed:** Mean wind speed in m/s

**Pressure Statistics**
- **Average:** Mean atmospheric pressure in hPa

**Data Count**
- **Total Records:** Number of measurements for the city

### How to Use

**Calculate Statistics:**
1. Click the "Statistics" tab
2. Enter a city name in the text field
3. Click "Calculate Stats" button
4. View statistics displayed below

**What You Need**
- The city must have recorded weather data
- Data is recorded when you search cities
- At least 1 record required per city

**Reading Statistics**
- All numbers formatted for clarity
- Compare different cities
- Track changes over time

### Example Statistics Display
```
STATISTICS FOR LONDON

Average Temperature: 15.2°C
Maximum Temperature: 22.5°C
Minimum Temperature: 8.3°C

Average Humidity: 65.0%
Average Wind Speed: 4.5 m/s
```

---

## 📁 Menu Options

### File Menu
- **Exit:** Close the application
  - Saves all data automatically
  - Safe to exit anytime

### Options Menu

**Clear History**
- Deletes all recorded weather data
- ⚠️ Cannot be undone
- Confirmation required
- Clears weather_log.csv file

**Export Data**
- Saves all weather data to CSV file
- Creates file: weather_export_YYYYMMDD_HHMMSS.csv
- Opens in Excel or text editor
- Useful for data backup or analysis

### Help Menu
- **About:** Shows version and feature information
  - Application name and version
  - Feature list
  - Technology stack

---

## 💡 Tips & Tricks

### 1. **Quick City Switching**
- Use Recent Cities buttons instead of typing
- Faster than searching every time
- Perfect for comparing weather in multiple cities

### 2. **Record Multiple Cities**
- Search different cities to build history
- Better statistics with more data
- Temperature charts show interesting patterns

### 3. **Monitor Weather Changes**
- Use Auto-Update feature
- Tracks how weather changes over time
- Updates every 5 minutes automatically

### 4. **Export Data for Analysis**
- Use "Export Data" from menu
- Open CSV in Excel or similar
- Create your own charts and analysis

### 5. **Keyboard Shortcuts**
- **ENTER key** in city search field = Search
- **Tab key** to move between fields
- **Alt+F4** to close application

### 6. **Data Persistence**
- All data saved automatically
- Historical data preserved between sessions
- Location history remembered

### 7. **Best Use Cases**
- **Weather Tracking:** Monitor changes over days/weeks
- **Comparison:** Check weather in multiple cities
- **Analysis:** View statistics and trends
- **Planning:** Use sunset/sunrise times for scheduling

### 8. **Improve Chart Visibility**
- Search more cities to get more data points
- Charts are better with 10+ data points
- Temperature variations become clearer

---

## 🔧 Troubleshooting

### Problem: Application Won't Start

**Solution 1: Check Python Installation**
```bash
python --version
```
Must be 3.7 or higher.

**Solution 2: Install Dependencies**
```bash
pip install -r requirements.txt
```

**Solution 3: Check File Permissions**
- Ensure you have read/write access to the folder
- Move project to a writable location

### Problem: "City not found" Error

**Causes:**
- City name spelled incorrectly
- Very small or unknown cities
- Invalid characters in name

**Solutions:**
- Check spelling carefully
- Use major cities first
- Try "New York" instead of just "York"
- Use English city names

### Problem: No Weather Data Displays

**Check:**
1. Internet connection is working
2. OpenWeatherMap API is accessible
3. City name is valid

**Solution:**
- Restart the application
- Check internet connection
- Try a different city

### Problem: Charts Not Displaying

**Causes:**
- No weather records yet
- Charts need at least 1 data point

**Solution:**
- Search for cities in Dashboard
- Records are created automatically
- Try "Refresh Chart" after searching

### Problem: "Export Data" Creates Empty File

**Cause:**
- No weather records saved yet

**Solution:**
- Search for cities first
- Wait for records to be created
- Then try export again

### Problem: Application Runs Slowly

**Solutions:**
- Close other applications
- Reduce chart rendering with fewer records
- Restart the application
- Check system RAM availability

### Problem: Auto-Update Not Working

**Checks:**
1. Is "Auto-Update" button green (ON)?
2. Have you searched a city?
3. Is internet connection stable?

**Solution:**
- Click Auto-Update button again to toggle
- Search a city again
- Check internet connection

---

## ❓ FAQ

### Q: Is an internet connection required?
**A:** Yes, to fetch real-time weather data from OpenWeatherMap API. You need active internet.

### Q: Is my data stored online?
**A:** No, all data is stored locally in the `data/` folder on your computer. No cloud sync.

### Q: Can I use this on Mac or Linux?
**A:** Yes! Python and tkinter work on all platforms.

### Q: How often does weather update?
**A:** Only when you search. Auto-Update feature updates every 5 minutes when enabled.

### Q: Can I delete specific records?
**A:** Currently, you can only clear all history. Individual record deletion coming in future versions.

### Q: What happens if I close without saving?
**A:** Everything is saved automatically. Safe to close anytime.

### Q: How many cities can I track?
**A:** Unlimited! The application handles as many records as disk space allows.

### Q: Can I change the units to Fahrenheit?
**A:** Currently only Celsius. Fahrenheit support coming in next version.

### Q: Is the API key safe?
**A:** The API key is free tier and doesn't contain sensitive data. However, keep it private.

### Q: Can multiple people use this?
**A:** Yes, but they'll share the same history file. Each user should have their own copy.

### Q: How do I backup my data?
**A:** Use "Export Data" from the menu to create a CSV file, then save it safely.

### Q: What if I accidentally clear history?
**A:** Unfortunately, it cannot be recovered. Always export before clearing.

### Q: Can I modify the code?
**A:** Yes! The project is open-source. Modify and improve as needed.

### Q: Where can I report bugs?
**A:** GitHub Issues: https://github.com/Tobi232/Weather-Calculator/issues

### Q: How do I contribute improvements?
**A:** Fork the repository and create a Pull Request. See DEPLOYMENT.md for details.

---

## 📱 Data Management

### Where Data is Stored
- **Weather History:** `data/weather_log.csv`
- **Location History:** `data/location_history.json`
- **Application Files:** `src/` folder

### Data Retention
- Weather records kept indefinitely
- Location history stores last 20 cities
- Can manually clear using menu option

### Backup Data
1. Click Menu → Options → Export Data
2. Save CSV file to safe location
3. Can be opened in Excel

### Clear Data Safely
1. Export data first (backup)
2. Click Menu → Options → Clear History
3. Confirm deletion
4. All history cleared

---

## 🔒 Privacy & Security

### Data Privacy
- No data sent to external servers except weather API
- All history stored locally
- No personal information collected

### API Security
- Uses OpenWeatherMap (reputable service)
- Standard HTTPS encryption
- Free tier API with usage limits

### Your Privacy
- No tracking
- No cookies
- No login required
- Completely local application

---

## 📚 Additional Resources

### Official Website
- OpenWeatherMap: https://openweathermap.org

### Python Documentation
- Python Official: https://python.org
- Tkinter Guide: https://docs.python.org/3/library/tkinter.html

### Project Repository
- GitHub: https://github.com/Tobi232/Weather-Calculator
- Report Issues: GitHub Issues
- Contribute: Create Pull Requests

### Related Documentation
- README.md - Project overview
- DEPLOYMENT.md - Developer guide
- PROJECT_SUMMARY.md - Academic report

---

## 🎓 Getting Help

### In-Application Help
- Hover over buttons (tooltips coming soon)
- Menu → Help → About

### Online Help
- GitHub Issues for bugs
- GitHub Discussions for questions
- Check README.md for more info

### Common Issues Checklist
- [ ] Python 3.7+ installed?
- [ ] All dependencies installed?
- [ ] Internet connection working?
- [ ] Data folder writable?
- [ ] No other app using port?

---

## 📞 Contact & Support

**For Issues & Bugs:**
Visit: https://github.com/Tobi232/Weather-Calculator/issues

**For Questions:**
Check: https://github.com/Tobi232/Weather-Calculator/discussions

**For Contributions:**
See: DEPLOYMENT.md for guidelines

---

## 📝 Version History

### Version 1.0 (Current)
- ✅ Multi-tab interface
- ✅ Real-time weather data
- ✅ Temperature history charts
- ✅ Weather statistics
- ✅ Data export feature
- ✅ Auto-update functionality

### Planned Features
- 📱 Mobile app version
- 🌐 Web version
- 🏠 Multiple location dashboard
- 🌡️ Fahrenheit support
- 📧 Weather alerts
- 🗓️ Weekly forecast

---

## ⚖️ License & Terms

This application is provided as-is for educational and personal use.

**License:** See GitHub repository for details

**Disclaimer:**
- Weather data is from third-party source
- Not liable for inaccurate data
- Use at your own discretion

---

**Thank you for using Weather Calculator Dashboard! 🌤️**

For the best experience, keep the application updated and check for new versions regularly.

**Last Updated:** January 23, 2026  
**Version:** 1.0  
**Status:** Production Ready
