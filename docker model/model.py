
from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:12434/engines/v1",
    api_key="docker"
)

response = client.chat.completions.create(
    model="llama3.2:1B-Q4_0",
    messages=[
        {
            "role": "system",
            "content": "You are a helpful AI assistant. Explain concepts in simple English with examples."
        },
        {
            "role": "user",
            "content": "What is Artificial Intelligence?"
        }
    ]
)

print(response.choices[0].message.content)
