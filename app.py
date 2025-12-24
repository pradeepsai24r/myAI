from bedrock_agentcore import BedrockAgentCoreApp
from strands import Agent, tool

app = BedrockAgentCoreApp()

@tool
def get_weather(city: str):
    """Fetches real-time weather."""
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