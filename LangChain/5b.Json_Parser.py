from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser

load_dotenv()

# Define the model
llm = HuggingFaceEndpoint(
    repo_id="google/gemma-2-2b-it",
    task="text-generation"
)

model = ChatHuggingFace(llm=llm)

parser = JsonOutputParser()

template = PromptTemplate(
    template='Give me 5 facts about {topic} \n {format_instruction}', #Here, {format_instruction} will always be filled with whatever parser.get_format_instructions() returns.
    
    
    input_variables=['topic'],
    
    
    partial_variables={'format_instruction': parser.get_format_instructions()} #If you’re using StructuredOutputParser or PydanticOutputParser, get_format_instructions() tells the LLM how to format its response (e.g., JSON, key-value pairs, etc.).
)

chain = template | model | parser

result = chain.invoke({'topic':'black hole'})

print(result)
