import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# Points the official OpenAI SDK to Groq's free endpoint
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY")
)

def translate_jargon(term: str, audience: str, temperature: float, max_tokens: int) -> str:
    system_prompt = (
        f"You are a technical communicator. Explain the user's technical concept "
        f"specifically tailored for a {audience}. Be concise, accurate, and clear."
    )

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",  # Free model hosted on Groq
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": term}
        ],
        temperature=temperature,
        max_tokens=max_tokens
    )

    return response.choices[0].message.content
