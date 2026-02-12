# from together import Together
# import os
# 
# API_KEY = "tgp_v1_jv9YSQvtIgaeJxCsGAG0UVaSZTA2wBtvMkt_DnHIKJo"
# 
# client = Together(api_key=API_KEY)
# 
# response = client.chat.completions.create(
#     model="deepseek-ai/DeepSeek-R1-Distill-Llama-70B-free",  # Ensure correct model
#     messages=[{"role": "user", "content": "What are some fun things to do in New York?"}],
# )
# 
# print(response.choices[0].message.content)
#

from together import Together

API_KEY = "tgp_v1_jv9YSQvtIgaeJxCsGAG0UVaSZTA2wBtvMkt_DnHIKJo"
client = Together(api_key=API_KEY)

# Store chat history
chat_history = []

def chat_with_ai(user_input):
    global chat_history

    # Append user input to history
    chat_history.append({"role": "user", "content": user_input})

    # Get response from model
    response = client.chat.completions.create(
        model="meta-llama/Llama-3.3-70B-Instruct-Turbo-Free",
        messages=chat_history,  # Send the entire chat history
    )

    # Get assistant's reply
    ai_reply = response.choices[0].message.content

    # Append AI response to history
    chat_history.append({"role": "assistant", "content": ai_reply})

    return ai_reply

# Example conversation loop
while True:
    user_input = input("You: ")
    print()
    if user_input.lower() in ["exit", "quit", "bye"]:
        print("Chatbot: Goodbye!")
        break

    ai_response = chat_with_ai(user_input)
    print(f"Chatbot: \n{ai_response}\n")
from together import Together

client = Together()

response = client.chat.completions.create(
    model="meta-llama/Llama-3.3-70B-Instruct-Turbo-Free",
    messages=[{"role": "user", "content": "What are some fun things to do in New York?"}]
)
print(response.choices[0].message.content)
