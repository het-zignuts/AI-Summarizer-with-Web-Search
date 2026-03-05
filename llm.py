from langchain_groq import ChatGroq
import json
from schemas import ResearchSummary
import os
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(api_key=os.getenv("GROQ_API_KEY"), temperature=0.0, model=os.getenv("MODEL"), max_completion_tokens=4096)

def summarize(topic, context):
    prompt = f"""
    You are a research assistant.

    Based ONLY on the context provided, return a STRICT JSON object.

    Do not include any text before or after JSON.
    Do not explain anything.
    Return valid parsable JSON only.

    Required JSON structure:
    {{
    "topic": string,
    "key_updates": list of strings,
    "dates_mentioned": list of strings,
    "companies_mentioned": list of strings,
    "sources": list of strings
    }}

    Topic: {topic}

    Context:
    {context}
    """
    response=llm.invoke(prompt)
    data=json.loads(response.content.strip())
    return ResearchSummary(**data)

    

    