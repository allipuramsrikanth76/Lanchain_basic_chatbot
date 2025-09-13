
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama


import streamlit as st
import os
from dotenv import load_dotenv


load_dotenv()

os.environ["LANGCHAIN_TRACING_V2"]="true"
os.environ["LANGCHAIN_API_KEY"]=os.getenv("LANGCHAIN_API_KEY")



##prompt Temaplate
prompt=ChatPromptTemplate.from_messages(
    [
        ("system", "you are a helpfull assistant. please response to the user"),
        ("user", "Question:{question}")
    ]
)

#streamlit
st.title('langchain demo with ollama api')
input_text = st.text_input("Search the topic u want")

#import ollama3 llm
llm = Ollama(model="llama3")
output_parser = StrOutputParser()
chain = prompt|llm|output_parser

if input_text:
    st.write(chain.invoke({"question": input_text}))






