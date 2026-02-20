# ChatPromptTemplate does tha same thing jo hmra custom made prompt template kerta tha

#Dynamic messages or templates

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import SystemMessage,HumanMessage

chat=ChatPromptTemplate([
    ('system',"You are a helpful {domain} expert"),
    ('human',"Explain in simple terms, what is {topic}")
])

prompt=chat.invoke({'domain':'cricket','topic':"dusra"})
print(prompt)
