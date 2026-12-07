import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables from .env file
load_dotenv()


def get_groq_client():
    """
    Initializes Groq client with groq_api_key from .env
    """
    load_dotenv()
    api_key = os.getenv("groq_api_key") or os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("groq_api_key not found. Please ensure 'groq_api_key' is set in your .env file.")
    return Groq(api_key=api_key)


def generate_response(
    prompt: str, 
    model: str = "llama-3.3-70b-versatile", 
    system_prompt: str = None
) -> str:
    """
    Generate completion using Groq client and groq_api_key
    """
    if not prompt or not prompt.strip():
        return "Please enter a valid prompt."

    client = get_groq_client()

    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    else:
        messages.append({
            "role": "system",
            "content": "You are a helpful AI assistant."
        })

    messages.append({"role": "user", "content": prompt})

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        max_tokens=600,
        temperature=0.7,
        top_p=0.9,
        seed=42,
        stop=None,
    )

    return response.choices[0].message.content


if __name__ == "__main__":
    prompt = "Explain how AI works in a few words"
    print(f"Prompt: {prompt}\n")
    try:
        output = generate_response(prompt, model="llama-3.3-70b-versatile")
        print("Response from Groq:\n", output)
    except Exception as err:
        print(f"Error: {err}")
