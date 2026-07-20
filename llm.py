from groq import Groq
from config import GROQ_MODEL_NAME,GROQ_API_KEY

client = Groq(api_key=GROQ_API_KEY)


def call_llm(messages):
    response = client.chat.completions.create(
        model=GROQ_MODEL_NAME,
        messages=messages,
        stop=["Observation:"]
    )
    return response.choices[0].message.content


