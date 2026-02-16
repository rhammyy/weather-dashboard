# Weather Dashboard

## Project Overview
A multi-interface weather application that fetches real-time weather data from the OpenWeatherMap API and presents it through three different user interfaces: a command-line interface (CLI), a desktop GUI using Tkinter, and a web application using Flask. This project demonstrates versatility in Python development and the ability to implement the same core functionality across different presentation layers.

## Features
- **Real-Time Weather Data**: Fetches current weather information using OpenWeatherMap API
- **Multiple Interface Options**: Three different implementations for various use cases
- **Comprehensive Weather Metrics**: Displays temperature, feels-like temperature, conditions, humidity, and wind speed
- **Error Handling**: Validates user input and handles API errors gracefully
- **Responsive Design**: Web and GUI interfaces feature modern, user-friendly layouts

## Project Structure

### `weather_cli.py`
Command-line interface implementation featuring:
- Continuous loop for multiple city queries
- Formatted text output with visual separators
- Simple exit command for user control
- Ideal for terminal-based workflows

### `weather_gui.py`
Desktop application using Tkinter with:
- Graphical user interface with custom styling
- Real-time search functionality
- Color-coded display with emoji indicators
- 400x400 pixel window with gradient background
- Event-driven button interaction

### `weather_web.py`
Flask web application providing:
- RESTful routing architecture
- Server-side rendering with Jinja2 templates
- POST request handling for form submissions
- Responsive error messaging
- Production-ready web interface

### `templates/index.html`
Frontend template featuring:
- Modern CSS3 gradient backgrounds
- Responsive card-based layout
- Form validation
- Conditional rendering for weather data and errors
- Mobile-friendly design principles

## Technical Implementation

### API Integration
All three implementations utilize the OpenWeatherMap API v2.5:
- **Endpoint**: `http://api.openweathermap.org/data/2.5/weather`
- **Parameters**: City name, API key, metric units
- **Response Format**: JSON
- **HTTP Library**: Python `requests` module

### Data Processing
The application extracts and displays:
- City name and country code
- Current temperature (°C)
- Perceived temperature (feels like)
- Weather conditions description
- Humidity percentage
- Wind speed (m/s)

### Error Handling
- Invalid city name detection
- Empty input validation
- API response code checking
- User-friendly error messages

## Setup and Installation

### Prerequisites
- Python 3.x
- pip package manager

### Required Libraries
```bash
pip install requests
pip install flask
```

**Note**: `tkinter` is included with standard Python installations.

### API Key Configuration
1. Sign up for a free API key at [OpenWeatherMap](https://openweathermap.org/api)
2. Replace the `API_KEY` variable in each Python file with your personal key
3. Keep your API key secure and never commit it to public repositories

## How to Run

### Command-Line Interface
```bash
python weather_cli.py
```
Enter city names when prompted. Type 'quit' to exit.

### Desktop GUI
```bash
python weather_gui.py
```
A window will appear. Enter a city name and click "Search".

### Web Application
```bash
python weather_web.py
```
Open a web browser and navigate to `http://127.0.0.1:5000/`

## File Organization
```
weather-dashboard/
│
├── weather_cli.py          # Command-line implementation
├── weather_gui.py          # Tkinter desktop GUI
├── weather_web.py          # Flask web application
└── templates/
    └── index.html          # HTML template for web interface
```

## Technical Highlights
- **API Integration**: RESTful API consumption with error handling
- **Multi-Paradigm Development**: CLI, GUI, and web implementations of the same functionality
- **Web Development**: Flask routing, template rendering, and form processing
- **GUI Programming**: Tkinter widgets, event handling, and custom styling
- **Data Parsing**: JSON response processing and data extraction
- **User Experience**: Input validation, error messages, and visual feedback across all interfaces

## Design Decisions
- **Metric Units**: Temperatures displayed in Celsius for international compatibility
- **Visual Indicators**: Emoji icons for enhanced readability
- **Gradient Styling**: Modern aesthetic with purple gradient themes
- **Separation of Concerns**: Each interface is self-contained for modularity
- **DRY Principle**: Core API logic abstracted into reusable functions

## Known Limitations
- Requires active internet connection
- API key exposed in source code (should use environment variables in production)
- Limited to current weather (no forecast functionality)
- No data caching (each query makes a new API request)
- Rate limited by OpenWeatherMap free tier (60 calls/minute)

## Future Enhancements
- Add 5-day weather forecast functionality
- Implement weather data caching to reduce API calls
- Store API key in environment variables
- Add temperature unit conversion (Celsius/Fahrenheit)
- Include weather icons/imagery
- Add geolocation support for automatic city detection
- Implement weather history tracking
- Create database storage for favorite cities

## Security Considerations
**Important**: The API key in this project is hardcoded for educational purposes. For production deployment:
- Use environment variables to store API keys
- Implement `.gitignore` to exclude sensitive configuration files
- Consider using a secrets management service
- Rotate API keys regularly

---

**Author**: College Programming Project  
**Technologies**: Python, Flask, Tkinter, HTML/CSS, OpenWeatherMap API
