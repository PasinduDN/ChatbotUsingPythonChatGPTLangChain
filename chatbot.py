import os
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

#Set Open ai api key
os.environ['OPENAI_API_KEY'] = ""

#Initialize the chatOpenAI model
llm = ChatOpenAI(
    model = "gpt-3.5-turbo",
    temperature = 0
)

#create a promt template
# prompt = ChatPromptTemplate.from_messages(
#     [
#         ("system", "You are an Inteligent Chatbot. Answer the fallowing question"),
#         ("user", "{question}")
#     ]
# )

#Initialize the output parser
parser = StrOutputParser()

#chain the prompt, LLM, and output parser
# chain = prompt | llm | parser

# question = "What is generative AI"

# response = chain.invoke({"question": question})

# print(response)

#create a promt template usingMessage placeholder from the question
# prompt = ChatPromptTemplate.from_messages(
#     [
#         SystemMessage(content="You are an interligent chatbot. answer the fallowing question."),
#         MessagesPlaceholder(variable_name="question")
#     ]
# )

#chain the prompt, LLM and output parser
# chain = prompt | llm | parser

# question = "What is generative AI"

# response = chain.invoke({"question": [HumanMessage(content=question)]})

# print(response)

prompt = ChatPromptTemplate.from_messages(
    [
        SystemMessage(content="You are an intelligent chatbot. answer the fallowing question."),
        MessagesPlaceholder(variable_name="history"),
        MessagesPlaceholder(variable_name="question")
    ]
)

#Define the converstaion History
history = [
    HumanMessage(content="My name is Pasindu"),
    AIMessage(content="Nice to meet you, pasindu! How Can I assist today?"),
    HumanMessage(content="what is 2+2"),
    AIMessage(content="4")
]

#chain the promt, LLM and output parser
chain = prompt| llm | parser

question = "What Is my last question ?"

response = chain.invoke({ "history": history, "question": [HumanMessage(content=question)]})

history.extend([HumanMessage(content=question), AIMessage(content=response)])

# print(response)
# print(history)

question = "What Is AI ?"

response = chain.invoke({ "history": history, "question": [HumanMessage(content=question)]})

history.extend([HumanMessage(content=question), AIMessage(content=response)])

# print(response)

question = "What Is MCP ?"

response = chain.invoke({ "history": history, "question": [HumanMessage(content=question)]})

history.extend([HumanMessage(content=question), AIMessage(content=response)])

# print(response)

question = "What Is My last question ?"

response = chain.invoke({ "history": history, "question": [HumanMessage(content=question)]})

history.extend([HumanMessage(content=question), AIMessage(content=response)])

print(history)

history[-2:]

print("____________________________________")

print(history)