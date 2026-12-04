
import os
from groq import Groq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
# Initialize Groq client
client = Groq(
    api_key=os.getenv("groq_api_key")
)
# Send request
response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role" : 'system',
            "content" : """You are help full mdeical assistant,
             do not answer any queries other than medical related"""
        },
        {
            "role": "user",
            "content": "Explain what flu is?"
        }
    ],
    
    max_tokens=100,
    temperature=0.7,
    top_p=0.9,
    seed=42,
    stop=None,

)
# Print response
print(response.choices[0].message.content)
