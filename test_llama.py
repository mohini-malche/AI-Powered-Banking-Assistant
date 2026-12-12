from ollama import chat

response = chat(
    model="phi3:mini",
    messages=[
        {
            "role": "user",
            "content": "What is NEFT?"
        }
    ]
)

print(response["message"]["content"])