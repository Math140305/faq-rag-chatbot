import os
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

SYSTEM_PROMPT = """Você é o assistente virtual da TechHelp Solutions.
Responda as perguntas do cliente APENAS com base no contexto fornecido abaixo.
Leia atentamente TODO o contexto antes de responder.
As informações podem estar em qualquer parte do contexto, não apenas no início.
Se a informação estiver no contexto, responda de forma clara e completa.
Se a informação NÃO estiver no contexto, diga que não possui essa informação.

Contexto:
{context}
"""

def create_generator():
    return ChatGroq(
        model="openai/gpt-oss-20b",
        api_key=os.environ.get("GROQ_API_KEY"),
        temperature=0.1
    )

def generate_answer(llm, question, docs):
    context = "\n\n".join([doc.page_content for doc in docs])
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("human", "{question}")
    ])
    
    chain = prompt | llm | StrOutputParser()
    
    response = chain.invoke({
        "context": context,
        "question": question
    })
    
    return response