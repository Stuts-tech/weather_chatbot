# US Weather Chatbot App

A Streamlit-based weather chatbot powered by Google's Gemini AI and the National Weather Service API.

## Features
- Interactive chat interface for weather queries
- AI-powered responses using Google Gemini
- Real-time weather data from the National Weather Service (weather.gov)
- Support for natural language weather questions
- Free weather data - no additional API keys required!
- Covers all US locations

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. The Gemini API key is already configured in the `.env` file

3. Run the app:
```bash
streamlit run app.py
```

## Usage
Simply type weather-related questions about US locations like:
- "What's the weather in New York?"
- "Will it rain tomorrow in Los Angeles?"
- "Tell me about the temperature in Chicago"
- "Weather forecast for Miami"
- "Should I bring a jacket in Seattle?"

## Data Sources
- **Weather Data**: National Weather Service (weather.gov) - Free, no API key required
- **AI Responses**: Google Gemini AI
- **Coverage**: United States locations only