# utils/query_handler.py
import os
import google.generativeai as genai
from langchain_google_genai import GoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_classic.chains.conversational_retrieval.base import (
    ConversationalRetrievalChain,
)


def setup_qa_system(vector_store):
    # Configure Gemini using API key (no SDK credentials)
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable is required.")

    os.environ["GOOGLE_API_KEY"] = api_key
    genai.configure(api_key=api_key)

    llm = GoogleGenerativeAI(
        model="gemini-2.5-flash",
        api_key=api_key,
        temperature=0.1,
    )

    prompt_template = """Use the following pieces of context to answer the question at the end. 
If you don't know the answer, just say that you don't know, don't try to make up an answer.

Context: {context}

Question: {question}
Answer: """

    PROMPT = PromptTemplate(
        template=prompt_template,
        input_variables=["context", "question"],
    )

    qa_system = ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=vector_store.as_retriever(search_kwargs={"k": 3}),
        return_source_documents=True,
        combine_docs_chain_kwargs={"prompt": PROMPT},
    )

    return qa_system


def ask_question(qa_system, question, chat_history):
    result = qa_system.invoke(
        {
            "question": question,
            "chat_history": chat_history,
        }
    )
    return result["answer"]