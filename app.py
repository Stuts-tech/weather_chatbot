import streamlit as st
import google.generativeai as genai
import requests
import json
import os
from dotenv import load_dotenv
from datetime import datetime

# Load environment variables
load_dotenv()

# Configure page
st.set_page_config(
    page_title="Weather Chatbot",
    page_icon="🌤️",
    layout="wide"
)

# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Configure Gemini AI
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

def get_coordinates_from_location(location):
    """Get coordinates from location name using NWS geocoding"""
    try:
        # Use a simple geocoding approach - in production you might want to use a dedicated geocoding service
        # For now, we'll use the NWS points API which works with coordinates
        # This is a simplified approach - you could integrate with geocoding APIs for better location resolution
        
        # Common US cities coordinates (expanded list)
        city_coords = {
            "new york": (40.7128, -74.0060),
            "los angeles": (34.0522, -118.2437),
            "chicago": (41.8781, -87.6298),
            "houston": (29.7604, -95.3698),
            "phoenix": (33.4484, -112.0740),
            "philadelphia": (39.9526, -75.1652),
            "san antonio": (29.4241, -98.4936),
            "san diego": (32.7157, -117.1611),
            "dallas": (32.7767, -96.7970),
            "san jose": (37.3382, -121.8863),
            "austin": (30.2672, -97.7431),
            "jacksonville": (30.3322, -81.6557),
            "san francisco": (37.7749, -122.4194),
            "columbus": (39.9612, -82.9988),
            "charlotte": (35.2271, -80.8431),
            "fort worth": (32.7555, -97.3308),
            "detroit": (42.3314, -83.0458),
            "el paso": (31.7619, -106.4850),
            "seattle": (47.6062, -122.3321),
            "denver": (39.7392, -104.9903),
            "washington": (38.9072, -77.0369),
            "boston": (42.3601, -71.0589),
            "memphis": (35.1495, -90.0490),
            "nashville": (36.1627, -86.7816),
            "baltimore": (39.2904, -76.6122),
            "oklahoma city": (35.4676, -97.5164),
            "portland": (45.5152, -122.6784),
            "las vegas": (36.1699, -115.1398),
            "louisville": (38.2527, -85.7585),
            "milwaukee": (43.0389, -87.9065),
            "albuquerque": (35.0844, -106.6504),
            "tucson": (32.2226, -110.9747),
            "fresno": (36.7378, -119.7871),
            "sacramento": (38.5816, -121.4944),
            "mesa": (33.4152, -111.8315),
            "kansas city": (39.0997, -94.5786),
            "atlanta": (33.7490, -84.3880),
            "long beach": (33.7701, -118.1937),
            "colorado springs": (38.8339, -104.8214),
            "raleigh": (35.7796, -78.6382),
            "miami": (25.7617, -80.1918),
            "virginia beach": (36.8529, -75.9780),
            "omaha": (41.2565, -95.9345),
            "oakland": (37.8044, -122.2711),
            "minneapolis": (44.9778, -93.2650),
            "tulsa": (36.1540, -95.9928),
            "arlington": (32.7357, -97.1081),
            "wichita": (37.6872, -97.3301),
            "tampa": (27.9506, -82.4572),
            "cleveland": (41.4993, -81.6944),
            "new orleans": (29.9511, -90.0715),
            "orlando": (28.5383, -81.3792),
            "anchorage": (61.2181, -149.9003),
            "honolulu": (21.3099, -157.8581),
            "cincinnati": (39.1031, -84.5120),
            "pittsburgh": (40.4406, -79.9959),
            "saint louis": (38.6270, -90.1994),
            "st louis": (38.6270, -90.1994),
            "st. louis": (38.6270, -90.1994),
            "buffalo": (42.8864, -78.8784),
            "riverside": (33.9533, -117.3961),
            "corpus christi": (27.8006, -97.3964),
            "lexington": (38.0406, -84.5037),
            "stockton": (37.9577, -121.2908),
            "saint paul": (44.9537, -93.0900),
            "st paul": (44.9537, -93.0900),
            "st. paul": (44.9537, -93.0900),
            "newark": (40.7357, -74.1724),
            "plano": (33.0198, -96.6989),
            "henderson": (36.0395, -114.9817),
            "lincoln": (40.8136, -96.7026),
            "greensboro": (36.0726, -79.7920),
            "chandler": (33.3062, -111.8413),
            "chula vista": (32.6401, -117.0842),
            "toledo": (41.6528, -83.5379),
            "madison": (43.0731, -89.4012),
            "gilbert": (33.3528, -111.7890),
            "reno": (39.5296, -119.8138),
            "winston salem": (36.0999, -80.2442),
            "winston-salem": (36.0999, -80.2442),
            "north las vegas": (36.1989, -115.1175),
            "irving": (32.8140, -96.9489),
            "chesapeake": (36.7682, -76.2875),
            "jersey city": (40.7178, -74.0431),
            "spokane": (47.6587, -117.4260),
            "garland": (32.9126, -96.6389),
            "fremont": (37.5485, -121.9886),
            "norfolk": (36.8508, -76.2859),
            "richmond": (37.5407, -77.4360),
            "boise": (43.6150, -116.2023),
            "san bernardino": (34.1083, -117.2898),
            "birmingham": (33.5207, -86.8025),
            "spokane": (47.6587, -117.4260),
            "rochester": (43.1566, -77.6088),
            "des moines": (41.5868, -93.6250),
            "modesto": (37.6391, -120.9969),
            "fayetteville": (35.0527, -78.8784),
            "tacoma": (47.2529, -122.4443),
            "oxnard": (34.1975, -119.1771),
            "fontana": (34.0922, -117.4350),
            "columbus": (32.4610, -84.9877),
            "montgomery": (32.3617, -86.2792),
            "moreno valley": (33.9425, -117.2297),
            "shreveport": (32.5252, -93.7502),
            "aurora": (39.7294, -104.8319),
            "yonkers": (40.9312, -73.8988),
            "akron": (41.0814, -81.5190),
            "huntington beach": (33.6603, -117.9992),
            "little rock": (34.7465, -92.2896),
            "amarillo": (35.2220, -101.8313),
            "glendale": (33.5387, -112.1860),
            "mobile": (30.6954, -88.0399),
            "grand rapids": (42.9634, -85.6681),
            "salt lake city": (40.7608, -111.8910),
            "tallahassee": (30.4518, -84.27277),
            "huntsville": (34.7304, -86.5861),
            "grand prairie": (32.7460, -96.9978),
            "knoxville": (35.9606, -83.9207),
            "worcester": (42.2626, -71.8023),
            "newport news": (37.0871, -76.4730),
            "brownsville": (25.9018, -97.4975),
            "overland park": (38.9822, -94.6708),
            "santa clarita": (34.3917, -118.5426),
            "providence": (41.8240, -71.4128),
            "garden grove": (33.7739, -117.9415),
            "chattanooga": (35.0456, -85.2672),
            "oceanside": (33.1959, -117.3795),
            "jackson": (32.2988, -90.1848),
            "fort lauderdale": (26.1224, -80.1373),
            "santa rosa": (38.4404, -122.7144),
            "rancho cucamonga": (34.1064, -117.5931),
            "port saint lucie": (27.2730, -80.3582),
            "tempe": (33.4255, -111.9400),
            "ontario": (34.0633, -117.6509),
            "vancouver": (45.6387, -122.6615),
            "cape coral": (26.5629, -81.9495),
            "sioux falls": (43.5446, -96.7311),
            "springfield": (39.7817, -89.6501),
            "peoria": (40.6936, -89.5890),
            "pembroke pines": (26.0073, -80.2962),
            "elk grove": (38.4088, -121.3716),
            "rockford": (42.2711, -89.0940),
            "palmdale": (34.5794, -118.1165),
            "corona": (33.8753, -117.5664),
            "salinas": (36.6777, -121.6555),
            "pomona": (34.0555, -117.7499),
            "paterson": (40.9168, -74.1718),
            "joliet": (41.5250, -88.0817),
            "naperville": (41.7508, -88.1535),
            "torrance": (33.8358, -118.3406),
            "bridgeport": (41.1865, -73.1952),
            "mesquite": (32.7668, -96.5991),
            "sterling heights": (42.5803, -83.0302),
            "carrollton": (32.9537, -96.8903),
            "boulder": (40.0150, -105.2705),
            "hayward": (37.6688, -122.0808),
            "dayton": (39.7589, -84.1916),
            "dayton ohio": (39.7589, -84.1916)
        }
        
        location_lower = location.lower().strip()
        
        # Remove common words that might interfere with matching
        location_clean = location_lower.replace(" city", "").replace(" ohio", "").replace(" texas", "").replace(" california", "").replace(" florida", "")
        
        # Direct match
        if location_lower in city_coords:
            return city_coords[location_lower]
        
        # Try cleaned version
        if location_clean in city_coords:
            return city_coords[location_clean]
            
        # Try without state names for common patterns
        location_parts = location_lower.split(",")
        if len(location_parts) > 1:
            city_part = location_parts[0].strip()
            if city_part in city_coords:
                return city_coords[city_part]
        
        # If exact match not found, try partial matching
        for city, coords in city_coords.items():
            if city in location_lower or location_lower.split()[0] in city:
                return coords
                
        return None
    except Exception:
        return None

def get_weather_data_nws(location):
    """Get weather data from National Weather Service API"""
    try:
        # Get coordinates from location
        coords = get_coordinates_from_location(location)
        if not coords:
            return None
            
        lat, lon = coords
        
        # Set headers as required by NWS API
        headers = {
            'User-Agent': '(WeatherChatbot, contact@example.com)'
        }
        
        # Get grid points
        points_url = f"https://api.weather.gov/points/{lat},{lon}"
        points_response = requests.get(points_url, headers=headers)
        
        if points_response.status_code != 200:
            return None
            
        points_data = points_response.json()
        
        # Get current observations
        forecast_url = points_data['properties']['forecast']
        forecast_response = requests.get(forecast_url, headers=headers)
        
        if forecast_response.status_code != 200:
            return None
            
        forecast_data = forecast_response.json()
        
        # Try to get current observations
        observation_stations_url = points_data['properties']['observationStations']
        stations_response = requests.get(observation_stations_url, headers=headers)
        
        current_temp = None
        current_conditions = None
        
        if stations_response.status_code == 200:
            stations_data = stations_response.json()
            if stations_data['features']:
                # Get the first station
                station_url = stations_data['features'][0]['id']
                current_obs_url = f"{station_url}/observations/latest"
                obs_response = requests.get(current_obs_url, headers=headers)
                
                if obs_response.status_code == 200:
                    obs_data = obs_response.json()
                    props = obs_data['properties']
                    
                    if props.get('temperature', {}).get('value'):
                        # Convert from Celsius to Fahrenheit if needed
                        temp_c = props['temperature']['value']
                        current_temp = round(temp_c * 9/5 + 32, 1) if temp_c else None
                    
                    current_conditions = props.get('textDescription', 'Unknown')
        
        # Format the response
        weather_info = {
            'location': location.title(),
            'current_temp': current_temp,
            'current_conditions': current_conditions,
            'forecast': forecast_data['properties']['periods'][:3]  # Get first 3 periods
        }
        
        return weather_info
        
    except Exception as e:
        print(f"Error fetching NWS weather data: {e}")
        return None

def extract_location_from_query(query):
    """Extract location from user query using Gemini AI"""
    try:
        prompt = f"""
        Extract the US city name from this weather query. If no specific US city is mentioned, return "unknown".
        Only return the city name (and state if mentioned), nothing else. Examples:
        - "weather in New York" -> "New York"
        - "temperature in Los Angeles, CA" -> "Los Angeles"
        - "how hot is it in Miami" -> "Miami"
        
        Query: {query}
        """
        response = model.generate_content(prompt)
        location = response.text.strip()
        return location if location.lower() != "unknown" else None
    except Exception as e:
        return None

def generate_weather_response(query, weather_data=None):
    """Generate AI response using Gemini"""
    try:
        if weather_data:
            weather_info = f"""
            Weather information for {weather_data['location']}:
            
            Current Conditions:
            - Temperature: {weather_data['current_temp']}°F (if available)
            - Conditions: {weather_data['current_conditions']}
            
            Forecast:
            """
            
            for period in weather_data['forecast']:
                weather_info += f"""
            - {period['name']}: {period['detailedForecast']}
            """
        else:
            weather_info = "No specific weather data available for the requested location. This might be because the location is not in our database of major US cities, or there was an issue accessing the weather service."
        
        prompt = f"""
        You are a helpful weather chatbot. Answer the user's weather question in a friendly and informative way.
        
        User question: {query}
        
        {weather_info}
        
        If you have weather data, use it to provide specific information. If you don't have weather data, explain that you need a major US city name and suggest some alternatives like asking about a nearby major city. You can provide general weather advice but mention that you don't have specific data for that location.
        Keep your response conversational and helpful. Use weather emojis where appropriate.
        Note: Weather data is from the National Weather Service and covers major US cities.
        """
        
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        error_msg = str(e)
        if "404" in error_msg and "models/" in error_msg:
            return "I'm having trouble connecting to my AI model. The model might be temporarily unavailable. Please try again in a moment, or check if your API key is valid."
        elif "API" in error_msg or "key" in error_msg.lower():
            return "There seems to be an issue with the API key. Please check if your Gemini API key is valid and has the necessary permissions."
        else:
            return f"I'm sorry, I encountered an error while processing your request: {error_msg}. Please try asking your question again."

# App Header
st.title("🌤️ US Weather Chatbot")
st.markdown("Ask me about the weather in any US city! Powered by the National Weather Service and Google Gemini AI.")

# Sidebar for API key status
with st.sidebar:
    st.header("⚙️ Configuration")
    
    if GEMINI_API_KEY:
        st.success("✅ Gemini AI: Connected")
    else:
        st.error("❌ Gemini AI: Not configured")
    
    st.success("✅ National Weather Service: Free API")
    st.markdown("*No API key required for weather data*")
    
    st.markdown("---")
    st.markdown("### Example Questions:")
    st.markdown("- What's the weather in New York?")
    st.markdown("- Is it raining in Los Angeles?")
    st.markdown("- Temperature in Chicago?")
    st.markdown("- Weather forecast for Miami?")
    st.markdown("- Should I bring an umbrella in Seattle?")
    
    st.markdown("---")
    st.markdown("### ℹ️ About")
    st.markdown("Weather data provided by the **National Weather Service** (weather.gov)")
    st.markdown("Covers **US locations only**")
    st.markdown("No API key required - completely free!")

# Chat interface
st.markdown("---")

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask me about the weather..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    # Generate response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            # Try to extract location from query
            location = extract_location_from_query(prompt)
            weather_data = None
            
            if location:
                weather_data = get_weather_data_nws(location)
            
            # Generate AI response
            response = generate_weather_response(prompt, weather_data)
            st.markdown(response)
    
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})

# Clear chat button
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Footer
st.markdown("---")
st.markdown("Built with ❤️ using Streamlit, Google Gemini AI, and National Weather Service API")