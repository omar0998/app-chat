from langchain_mistralai import MistralAIEmbeddings, ChatMistralAI
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.output_parsers import StrOutputParser
from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import Chroma
from langchain_classic.chains import (create_retrieval_chain, create_history_aware_retriever)
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.messages import HumanMessage, AIMessage
import streamlit as st
import os
from dotenv import load_dotenv
import warnings
warnings.filterwarnings("ignore")

load_dotenv()

embeddings = MistralAIEmbeddings(model="mistral-embed",api_key=os.getenv("MISTRAL_API_KEY"))
llm = ChatMistralAI(model="mistral-large-latest", temperature=0.2,api_key=os.getenv("MISTRAL_API_KEY"))
chat_history = []

contextualize_q_system_prompt = ("Given a chat history and the latest user question {input} which might reference context in the chat history, formulate a standalone question which can be understood without the chat history. Do NOT answer the question, just reformulate it if needed and otherwise return it as is.")
contextualize_prompt = ChatPromptTemplate.from_messages(
  [
  ("system",contextualize_q_system_prompt),
  MessagesPlaceholder("chat_history"),
  ("human", "{input}"),
  ]
)

qa_system_prompt = """You are a helpful assistant for Golden Taste Restaurant.
Use the following context to answer questions about the restaurant.
Be concise and avoid repeating previous context in your new answers.
If the context doesn't contain the answer, say you don't have that specific information.

Context: {context}"""
qa_prompt = ChatPromptTemplate.from_messages(
  [
  ("system",qa_system_prompt),
  MessagesPlaceholder("chat_history"),
  ("human", "{input}"),
  ]
)

#Indexing the data
data = TextLoader("./data/faq.txt").load()
text_splitter = RecursiveCharacterTextSplitter(chunk_size=600, chunk_overlap=100, separators=["\n\n", "\n", ".", "?"])
chunks = text_splitter.split_documents(data)
db = Chroma.from_documents(chunks, embeddings)
retriever = db.as_retriever(search_kwargs={"k": 4}) 
print("Vector store and retriever created successfully")

#Retrieve chat history
chat_retriever = create_history_aware_retriever(
  llm,
  retriever,
  contextualize_prompt)

# Retrieve and generate 
question_answer_chain = create_stuff_documents_chain(llm, qa_prompt)

def generate_response(query):
  """ Generate a response to a user query"""
  rag_chain = create_retrieval_chain(
    chat_retriever,
    question_answer_chain,)
  return rag_chain.invoke({"chat_history":chat_history,"input":query})

def query(query):
    """ Query and generate a response"""
    response = generate_response(query)
    chat_history.extend([
      HumanMessage(content=query), 
      AIMessage(content=response["answer"])])
    return response
