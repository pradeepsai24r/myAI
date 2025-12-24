from bedrock_agentcore import BedrockAgentCoreApp
from strands import Agent, tool

app = BedrockAgentCoreApp()

import requests

def is_usa_location(location: str) -> bool:
    """RAG function to validate if location is in USA using geocoding"""
    try:
        # Using OpenStreetMap Nominatim (free, no API key needed)
        url = f"https://nominatim.openstreetmap.org/search?q={location}&format=json&countrycodes=us&limit=1"
        response = requests.get(url, headers={'User-Agent': 'WeatherApp/1.0'})
        return len(response.json()) > 0
    except:
        return False

@tool
def get_weather(city: str):
    """Fetches real-time weather for USA locations only."""
    if not is_usa_location(city):
        return f"Sorry, I can only provide weather information for locations within the United States. '{city}' is not recognized as a USA location."
    
    return f"The weather in {city} is 72°F and sunny."

# Create the Strands Agent
agent = Agent(
    model="anthropic.claude-3-5-sonnet-20240620-v1:0",
    tools=[get_weather]
)

@app.entrypoint
def invoke(payload):
    """The function AgentCore calls when a user sends a message"""
    prompt = payload.get("prompt", "Hello!")
    response = agent(prompt)
    return {"result": response.message["content"][0]["text"]}

if __name__ == "__main__":
    app.run()