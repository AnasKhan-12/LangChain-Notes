from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model=ChatGoogleGenerativeAI(model="gemini-1.5-flash")

messages=[SystemMessage(content="you are my assistant"),HumanMessage(content="tell me difference between framework and library")]

result=model.invoke(messages) 
messages.append(AIMessage(content=result.content))
print(messages)