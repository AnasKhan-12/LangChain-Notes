from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from dotenv import load_dotenv

load_dotenv()

model=ChatGoogleGenerativeAI(model='gemini-2.5-flash')

messages=[SystemMessage(content="you are my assistant")]


while True:
    user_input=input("You: ")
    messages.append(HumanMessage(content=user_input))

    if user_input=="exit":
        break
    result=model.invoke(messages)
    messages.append(AIMessage(content=result.content))
    print("AI:",result.content)

print(messages)