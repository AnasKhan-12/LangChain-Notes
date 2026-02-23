from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from typing import TypedDict, Annotated , Optional,Literal
load_dotenv()

# annotation: a note by way of explanation or comment added to a text or diagram.

# model=ChatGoogleGenerativeAI(model="gemini-1.5-flash")
# # usuall we make model =googlegenai().... and then model.invoke("prompt") but now here things are different

# #schema

# class Review(TypedDict):
#     summary:str  # summary string format ma return kery
#     sentiment:str

# structure_model=model.with_structured_output(Review)

# result = structure_model.invoke("""th hardware is very good but the software is not up to the mark it feels laggy.
#                                  UI looks outdates. oping to get a software update""")

# print(result['sentiment'])


model=ChatGoogleGenerativeAI(model="gemini-2.5-flash")
# usuall we make model =googlegenai().... and then model.invoke("prompt") but now here things are different

#schema

class Review(TypedDict):
 # use annotation for adding a brief line for helping our llm
    key_themes: Annotated[list[str], "Write down all the key themes discussed in the review in a list"]


    summary:Annotated[str,"generate a summary of what the user thinks about the product"] 
    
    # in this way we can secifiy our llm that you have to make a generate a summary 
    
    sentiment: Annotated[Literal["pos", "neg"], "Return sentiment of the review either negative, positive or neutral"]

    
    #optional method in annotated

    pros: Annotated[Optional[list[str]], "Write down all the pros inside a list"]
    cons: Annotated[Optional[list[str]], "Write down all the cons inside a list"]

structure_model=model.with_structured_output(Review)

result = structure_model.invoke("""I recently upgraded to the Samsung Galaxy S24 Ultra, and I must say, it's an absolute powerhouse! The Snapdragon 8 Gen 3 processor makes everything lightning fast—whether I'm gaming, multitasking, or editing photos. The 5000mAh battery easily lasts a full day even with heavy use, and the 45W fast charging is a lifesaver.

The S-Pen integration is a great touch for note-taking and quick sketches, though I don't use it often. What really blew me away is the 200MP camera—the night mode is stunning, capturing crisp, vibrant images even in low light. Zooming up to 100x actually works well for distant objects, but anything beyond 30x loses quality.

However, the weight and size make it a bit uncomfortable for one-handed use. Also, Samsung's One UI still comes with bloatware—why do I need five different Samsung apps for things Google already provides? The $1,300 price tag is also a hard pill to swallow.

Pros:
Insanely powerful processor (great for gaming and productivity)
Stunning 200MP camera with incredible zoom capabilities
Long battery life with fast charging
S-Pen support is unique and useful

""")

print(result['sentiment'])
#print(result.get('sentiment'))