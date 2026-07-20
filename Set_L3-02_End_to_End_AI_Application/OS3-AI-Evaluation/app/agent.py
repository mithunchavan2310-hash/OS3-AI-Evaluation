import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

class AIAgent:

    def get_response(self, message: str):
        try:
            chat_completion = client.chat.completions.create(
                messages=[
                    {
                        "role": "user",
                        "content": message
                    }
                ],
                model="llama-3.3-70b-versatile"
            )

            return chat_completion.choices[0].message.content

        except Exception as e:
            return f"Error: {e}"