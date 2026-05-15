import json
import openai
import random
import gradio as gr

# Option 1: Simplified tools format (try this first)
tools = [
    {
        "name": "get_weather",
        "description": "Get the weather for a given city",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "The city for which the customer wants to know the weather"
                }
            },
            "required": ["city"]
        }
    },
    {
        "name": "get_city",
        "description": "Get a list of cities for which the customer can ask about the weather",
        "parameters": {
            "type": "object",
            "properties": {}
        }
    }
]

# Option 2: Alternative format with functions key
tools_alt = {
    "functions": [
        {
            "name": "get_weather",
            "description": "Get the weather for a given city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "The city for which the customer wants to know the weather"
                    }
                },
                "required": ["city"]
            }
        },
        {
            "name": "get_city",
            "description": "Get a list of cities for which the customer can ask about the weather",
            "parameters": {
                "type": "object",
                "properties": {}
            }
        }
    ]
}

def get_city():
    names = ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix',
             'Philadelphia', 'San Antonio', 'San Diego', 'Dallas', 'San Jose']
    return names

def get_weather(city):
    citys = city.lower()
    print("Fetching weather for:", citys)
  
    weather_data = {
        'new york': random.choice(['Sunny, 25°C', 'Rainy, 29°C', 'Sunny, 26°C', 'Sunny, 33°C', 'Cloudy, 24°C']),
        'los angeles': random.choice(['Sunny, 25°C', 'Rainy, 29°C', 'Sunny, 26°C', 'Sunny, 33°C', 'Cloudy, 24°C']),
        'chicago': random.choice(['Sunny, 25°C', 'Rainy, 29°C', 'Sunny, 26°C', 'Sunny, 33°C', 'Cloudy, 24°C']),
        'houston': random.choice(['Sunny, 25°C', 'Rainy, 29°C', 'Sunny, 26°C', 'Sunny, 33°C', 'Cloudy, 24°C']),
        'phoenix': random.choice(['Sunny, 25°C', 'Rainy, 29°C', 'Sunny, 26°C', 'Sunny, 33°C', 'Cloudy, 24°C']),
        'philadelphia': random.choice(['Sunny, 25°C', 'Rainy, 29°C', 'Sunny, 26°C', 'Sunny, 33°C', 'Cloudy, 24°C']),
        'san antonio': random.choice(['Sunny, 25°C', 'Rainy, 29°C', 'Sunny, 26°C', 'Sunny, 33°C', 'Cloudy, 24°C']),
        'san diego': random.choice(['Sunny, 25°C', 'Rainy, 29°C', 'Sunny, 26°C', 'Sunny, 33°C', 'Cloudy, 24°C']),
        'dallas': random.choice(['Sunny, 25°C', 'Rainy, 29°C', 'Sunny, 26°C', 'Sunny, 33°C', 'Cloudy, 24°C']),
        'san jose': random.choice(['Sunny, 25°C', 'Rainy, 29°C', 'Sunny, 26°C', 'Sunny, 33°C', 'Cloudy, 24°C']),
    }
    return weather_data.get(citys, "Weather data not available")

system_message = """You are a helpful assistant that provides weather information for various cities.
Your task is to respond to user queries about the weather by either providing the current weather for a specified city or listing available cities if requested.
When the user asks about the weather, you should call the get_weather function with the specified city.
If the user asks for a list of cities, you should call the get_city function to provide that information.
If the user asks for the weather in a city that is not available, respond with "Weather data not available"."""


MODEL = "llama3.2"
openai = OpenAI(base_url='http://localhost:11434/v1', api_key='ollama')

def chat(message, history):
    if not message or message.strip() == "":
        return "Please provide a valid message."
    
    messages = [{"role": "system", "content": system_message}]
    
    # Add history
    for msg in history:
        if isinstance(msg, dict) and msg.get("content"):
            messages.append(msg)
    
    messages.append({"role": "user", "content": message})
    
    try:
        # Try Option 1: Simple tools format
        response = openai.chat.completions.create(
            model="llama3.2",
            messages=messages,
            tools=tools,  # Try the simplified format first
            tool_choice="auto"
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        try:
            # Try Option 2: Functions format
            response = openai.chat.completions.create(
                model="llama3.2",
                messages=messages,
                functions=tools_alt["functions"],  # Use functions parameter instead
                function_call="auto"
            )
            
            return response.choices[0].message.content
            
        except Exception as e2:
            try:
                # Try Option 3: No tools (fallback)
                response = openai.chat.completions.create(
                    model="llama3.2",
                    messages=messages
                )
                
                return response.choices[0].message.content + " (Note: Tool calling not supported)"
                
            except Exception as e3:
                return f"Error: {str(e3)}"

# Launch Gradio interface
if __name__ == "__main__":
    gr.ChatInterface(fn=chat, type="messages").launch(share=True)