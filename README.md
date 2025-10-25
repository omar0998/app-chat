# Golden Taste Restaurant AI Chatbot 🍽️

This is a Python application that uses **MistralAI** LLM** and **LangChain** to generate intelligent, context-aware responses to customer queries about the Golden Taste Restaurant. The chatbot can run as a **CLI app** or a **Streamlit web app**.

---

## **Install Python** ![Python](img/python_65.png)

A [Quick Guide for Installing](https://github.com/PackeTsar/Install-Python/blob/master/README.md#install-python-) Python on Common Operating Systems.

---

## Create a virtual environment:

**MacOS/Linux**:
```bash
python3 -m venv env
```

**Windows**:
```bash
python -m venv env
```

---

## Activate the virtual environment:

**MacOS/Linux**:
```bash
source env/bin/activate
```

**Windows**:
```bash
.\env\Scripts\activate
```

---

## Installation: Install the necessary dependencies by running the following commands:

**MacOS/Linux**:
```bash
pip3 install -r requirements.txt
pip3 install -U langchain
pip3 install -U langchain-mistralai

```

**Windows**:
```bash
pip install -r requirements.txt
pip install -U langchain
pip install -U langchain-mistralai

```

---

## Obtain an MistralAI API key

Get the MistralAI API key [MistralAI](https://admin.mistral.ai/organization/api-keys) 
```bash
MISTRAL_API_KEY= "***********"
```

---

## Run the application

**CLI Version**:
**MacOS/Linux & Windows**:
```bash
python main.py
```

**Streamlit Web App**:
```bash
streamlit run app.py
```

- The CLI allows interactive question-answering.  
- The Streamlit app provides a browser-based chat interface.

---

## Contributing

This repository is intended for **educational purposes** and demonstrates how to build an AI-powered restaurant chatbot.  
For suggestions or improvements, feel free to experiment locally or reach out with feedback.

