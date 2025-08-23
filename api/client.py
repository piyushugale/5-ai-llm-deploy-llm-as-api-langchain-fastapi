# This is FrontEnd that will interact with APIs
import requests
import streamlit as st

def get_openai_response(input_text):
    response = requests.post("http://localhost:8000/essay", json={'topic': input_text})
    return response.json()['response']


def get_ollama_response(input_text):
    response = requests.post("http://localhost:8000/poem", json={'topic': input_text})
    return response.json()['response']   


# Create Streamlit App 

st.title("Langchain with LLAMA API")
input_text1=st.text_input("Write an essay on")
input_text2=st.text_input("Write an poem on")

if input_text1:
    st.write(get_openai_response(input_text1))

if input_text2:
    st.write(get_ollama_response(input_text2))