import streamlit as st
import openai
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, AIMessage

import os
from dotenv import load_dotenv

load_dotenv()

## Langsmith Tracking
os.environ['LANGCHAIN_API_KEY'] = os.getenv('LANGCHAIN_API_KEY')
os.environ['LANGCHAIN_TRACING_V2'] = "true"
os.environ["LANGCHAIN_PROJECT"] = "Q&A Chatbot with OPENAI"

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant that answers questions based on the provided context."),
        ("user", "Question:{question}"),
        
    ]
)

def generate_response(question, api_key,llm,temperature,max_tokens):
    openai.api_key = api_key
    model= ChatOpenAI(model=llm)
    output_parser = StrOutputParser()
    chain= prompt | model | output_parser
    answer=chain.invoke({"question": question})
    return answer

## Title of the app
st.title("Q&A Chatbot with OPENAI")

# Sidebar for settings
st.sidebar.title("Settings")
api_key = st.sidebar.text_input("Enter your OpenAI API Key", type="password")

# Drop for to select various OpenAI models
llm = st.sidebar.selectbox(
    "Select OpenAI Model",
    ["gpt-3.5-turbo", "gpt-4", "gpt-4-1106-preview"]
)   

# Adjust response parameters
temperature = st.sidebar.slider("Temperature", min_value=0.0, max_value=1.0, value=0.7)
max_tokens = st.sidebar.slider("Max Tokens", min_value=50, max_value=1000, value=150)

## Main interface for user input
st.write("Ask a question:")
user_input = st.text_input("Your Question")

if user_input:
    response= generate_response(user_input, api_key, llm, temperature, max_tokens)
    st.write("Response:")
    st.write(response)
else:
    st.write("Please enter a question to get a response.")


