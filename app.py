from chatbot.graph import build_graph
from chatbot.tts import speak


graph = build_graph()

print("\nVoice Chatbot Started")
print("Type 'exit' to quit\n")


while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    result = graph.invoke({
        "user_input": user_input
    })

    response = result["response"]

    print(f"\nBot: {response}\n")

    # Speak response
    speak(response)