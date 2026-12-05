import os
import streamlit as st
import pickle
import time
from langchain_groq import ChatGroq
from langchain.chains import RetrievalQAWithSourcesChain
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.document_loaders import UnstructuredURLloader
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import FAISS

from dotenv import load_dotenv
load_dotenv() #take environment variables from .env

st.title("News Research Tool 📈")

st.sidebar.title("News Article URLs")

for i in range(3):
    st.sidebar.text_input(f"URL {i+1}")

process_url_clicked = st.sidebar.button("Process URLs")

if process_url_clicked:
    pass