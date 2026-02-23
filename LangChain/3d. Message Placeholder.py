from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

chat_template=ChatPromptTemplate([('system','You are a helpful customer support agent'),
                                  MessagesPlaceholder(variable_name='chat_history111'), # this gives all the history to our llm
                                  ('human','{query}')])

chat_histroy=[]
#load chat history
with open("chat_history.txt") as f:
    chat_histroy.extend(f.readlines()) # list_name.extend(iterable)

print(chat_histroy)

#create prompt

prompt = chat_template.invoke({'chat_history111':chat_histroy, 'query':'Where is my refund'}) # if we dont add a message placeholder with all the previous history our llm wont know which refund is the user talking about ab smjhyyyy message placeholder koooo

print(prompt)