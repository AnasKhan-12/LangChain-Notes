# jb ham apny llm ky response sy content nikal lyty hain .content ker ky phir string parser ki zaroort kiun?
# why stroutput parser? ---> because simple .content wla code kind of long and inefficient hta ha 

# -------------------without StrOutput---------------# 

# from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
# from dotenv import load_dotenv
# from langchain_core.prompts import PromptTemplate

# load_dotenv()

# llm = HuggingFaceEndpoint(
#     repo_id="google/gemma-2-2b-it",
#     task="text-generation"
# )

# model = ChatHuggingFace(llm=llm)

# # 1st prompt -> detailed report
# template1 = PromptTemplate(
#     template='Write a detailed report on {topic}',
#     input_variables=['topic']
# )

# # 2nd prompt -> summary
# template2 = PromptTemplate(
#     template='Write a 5 line summary on the following text. /n {text}',
#     input_variables=['text']
# )

# prompt1 = template1.invoke({'topic':'black hole'})

# result = model.invoke(prompt1)

# prompt2 = template2.invoke({'text':result.content})

# result1 = model.invoke(prompt2)

# print(result1.content)


#----------------------------------------with StrOutput---------------------------------------------#
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model=ChatGoogleGenerativeAI(model='gemini-2.5-flash')

# 1st prompt template

template1=PromptTemplate(
    template= "Write a detailed report on {topic}",
    input_variables=['topic']
)

# 2nd template
template2=PromptTemplate(
    template= "Write a 5 line summary on following text \n {text}",
    input_variables=['text']
)


parser=StrOutputParser()

chain=template1 | model|parser|template2 | model|  parser
result=chain.invoke({'topic':"blackhole"})

print(result)
