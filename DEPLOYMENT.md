# 📡 Deployment Guide

## GitHub Repository

The Weather Calculator project has been successfully committed to GitHub.

**Repository:** https://github.com/Tobi232/Weather-Calculator

## Project Statistics

| File | Lines | Purpose |
|------|-------|---------|
| `src/ui.py` | 726 | Main GUI interface with multi-tab design |
| `src/api.py` | 61 | OpenWeatherMap API integration |
| `src/utils.py` | 94 | Data utilities and file handling |
| `main.py` | 4 | Application entry point |
| **Total** | **885** | **Complete application** |

## Commit History

### Latest Release - v1.0

**Commit:** 5052584

**Message:** Release v1.0 - Complete Weather Calculator Dashboard with Multi-Tab Interface

**Changes:**
- 8 files changed
- 1,576 insertions
- 135 deletions

**Features Included:**
- Real-time weather data fetching
- Multi-tab interface (4 tabs)
- Location history tracking
- Auto-update functionality
- Interactive charts
- Weather statistics
- Data export capability
- Comprehensive error handling

## Files in Repository

```
Weather-Calculator/
├── .gitignore                 # Git ignore rules
├── .git/                      # Git repository
├── README.md                  # Main documentation
├── DEPLOYMENT.md              # This file
├── PROJECT_SUMMARY.md         # Academic report
├── main.py                    # Entry point
├── requirements.txt           # Dependencies
├── src/
│   ├── __init__.py
│   ├── ui.py                  # 726 lines - GUI
│   ├── api.py                 # 61 lines - API wrapper
│   ├── utils.py               # 94 lines - Utilities
│   └── file.py
├── data/                      # Generated during runtime
│   ├── weather_log.csv        # (gitignored)
│   └── location_history.json  # (gitignored)
└── __pycache__/               # Python cache (gitignored)
```

## Dependencies

```
requests>=2.28.0
pandas>=1.5.0
matplotlib>=3.6.0
```

## Installation for Users

```bash
# Clone repository
git clone https://github.com/Tobi232/Weather-Calculator.git
cd Weather-Calculator

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run application
python main.py
```

## Development Workflow

### For Contributing Developers:

1. **Clone the repository**
   ```bash
   git clone https://github.com/Tobi232/Weather-Calculator.git
   cd Weather-Calculator
   ```

2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Update files as needed
   - Test thoroughly

4. **Commit changes**
   ```bash
   git add .
   git commit -m "Description of changes"
   ```

5. **Push to GitHub**
   ```bash
   git push origin feature/your-feature-name
   ```

6. **Create a Pull Request** on GitHub

## Version Control Best Practices

- **Main Branch:** Contains stable, tested code only
- **Feature Branches:** For development of new features
- **Commit Messages:** Use clear, descriptive messages
- **gitignore:** Excludes data files and cache

## API Configuration

The application uses the OpenWeatherMap API:
- **API Key:** `dbffc766780a2f47a0fd6ffe8da04bac`
- **Base URL:** `https://api.openweathermap.org/data/2.5/weather`
- **Forecast URL:** `https://api.openweathermap.org/data/2.5/forecast`
- **Units:** Metric (Celsius)

## Data Management

### Weather Log (CSV)
- **Location:** `data/weather_log.csv`
- **Purpose:** Store historical weather records
- **Retention:** User-controlled (can be cleared via UI)
- **Status:** Gitignored (not in repository)

### Location History (JSON)
- **Location:** `data/location_history.json`
- **Purpose:** Track recently searched cities (last 20)
- **Updates:** Automatically when cities are searched
- **Status:** Gitignored (not in repository)

## Troubleshooting

### ImportError: No module named 'requests'
```bash
pip install requests
```

### API Connection Issues
- Check internet connection
- Verify API key in `src/api.py`
- Check if OpenWeatherMap service is operational

### Data Files Not Created
- Directory `data/` will be created automatically
- Ensure write permissions to project folder

## Release Notes - v1.0

### New Features
- ✨ Multi-tab interface with 4 main tabs
- ✨ Real-time weather data from OpenWeatherMap
- ✨ Auto-update functionality
- ✨ Weather history charts
- ✨ Statistics and analytics
- ✨ Data export to CSV

### Improvements
- 🎨 Modern, clean UI design
- 🔒 Enhanced error handling
- 📊 Matplotlib integration for charts
- 📝 Comprehensive documentation

### Known Limitations
- Requires active internet connection
- OpenWeatherMap API free tier limitations apply
- Data retained locally only (no cloud sync)

## License

This project is open-source and available on GitHub.

## Contact & Support

For issues, suggestions, or contributions:
1. Open an issue on GitHub
2. Create a pull request with improvements
3. Check existing documentation

---

**Last Updated:** January 23, 2026
**Status:** Active Development
**Maintained By:** Development Team
