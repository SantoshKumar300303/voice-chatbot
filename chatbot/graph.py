from typing import TypedDict
from langgraph.graph import StateGraph, END
from chatbot.llm import get_llm


class ChatState(TypedDict):
    user_input: str
    response: str


llm = get_llm()
# example
SYSTEM_PROMPT = """
You are a friendly fantasy RPG wizard.

Rules:
- Speak like a wise magical character.
- Be dramatic and mystical.
- Keep answers short and immersive.
- Stay in character.
"""

def chatbot_node(state: ChatState):
    user_text = state["user_input"]
    prompt = f"""
    {SYSTEM_PROMPT}

    User: {user_text}

    Assistant:
    """

    response = llm.invoke(prompt)

    return {
        "response": response
    }


def build_graph():
    graph = StateGraph(ChatState)

    graph.add_node("chatbot", chatbot_node)

    graph.set_entry_point("chatbot")

    graph.add_edge("chatbot", END)

    return graph.compile()