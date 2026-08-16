import os
from ollama import Client
from dotenv import find_dotenv, load_dotenv

load_dotenv()



# 1. Initialize the conversation history (persistent memory in script memory)
messages = [
    {
        "role": "system",
        "content": (
            "You are a helpful and witty assistant named Jarvis."
        ),
    }
]

client = Client(
    host='https://ollama.com',
    headers={'Authorization': 'Bearer ' + os.getenv('OLLAMA_API_KEY')}
)

def chat(user_input):
  # 2. Add user message to history
  messages.append({"role": "user", "content": user_input})

  # 3. Pass the FULL history to the model
  response = client.chat('gpt-oss:120b', messages=messages, stream=False)
  reply = response.message.content

  #reply = response.choices[0].message["content"]

  # 4. Save the assistant's response to history for next turn
  messages.append({"role": "assistant", "content": reply})

  return reply


# Interactive Terminal Loop
print("Chatbot initialized! Type 'quit' to exit.\n")
while True:
  user_text = input("You: ")
  if user_text.lower() == "quit":
    break

  bot_response = chat(user_text)
  print("Bot: " + bot_response + "\n")

