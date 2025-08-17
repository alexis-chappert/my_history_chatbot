# chatbot.py
import os
import random
from dotenv import load_dotenv
from openai import OpenAI

# Load .env file from the same folder as this script
load_dotenv()  # automatically looks for a .env file in the current folder

# Get the API key
api_key = os.getenv("OPENAI_API_KEY")

# Check if the API key was loaded
if not api_key:
    raise ValueError(
        "API key not found! Make sure you have a .env file with "
        "OPENAI_API_KEY=your_key_here in the same folder as chatbot.py"
    )

# Initialize OpenAI client
client = OpenAI(api_key=api_key)

# Categories of facts
categories = ["Middle Ages", "Ancient Egypt", "Roman Republic"]

def get_random_category():
    return random.choice(categories)

def get_facts(category):
    prompt = f"Give me 10 random facts about {category}."
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=500
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    category = get_random_category()
    print(f"Category: {category}\n")
    facts = get_facts(category)
    print(facts)
