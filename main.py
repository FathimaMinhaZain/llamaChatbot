from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

template = """
Answer the question below.

Here is the conversation history: {context}

Question: {question}

Answer: 

"""

model = OllamaLLM(model="llama3")
prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

def chat_response(question: str, context: str = "") -> str:
    """
    Return the model reply for question given context.
    """
    result = chain.invoke({"context": context, "question": question})
    # ensure a string is returned
    return str(result)

def handle_conversation():
    context = ""
    print("welcome: type 'exit' to quit")
    while True:
        user_input = input("you: ")
        if user_input.lower() == "exit":
            break
        result = chat_response(user_input, context)
        print("bot: ", result)
        context += f"\nUser: {user_input}\nBot: {result}"

if __name__ == "__main__":
    handle_conversation()