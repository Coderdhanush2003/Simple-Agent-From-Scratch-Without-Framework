from config import GEMINI_API_KEY,GEMINI_MODEL_NAME,TEXT_EMBEDDING_MODEL
from google import genai
from sqlalchemy.orm import Session
from database import engine
from model import UserContent,UserVector

def calculator(expression:str):
    try:
        allowed_chars = '0123456789+-/* '    
        if not all(char in allowed_chars for char in expression):
            return "Invalid Characters in the expression"
        result = eval(expression,{"__builtins__":{}})
        return str(result)
    except Exception as e:
        return f"Calculation error : {e}"

def word_count(text:str):
    words = text.split(" ")
    return str(len(words))

def reverse_text(text:str):
    reversed_text = text[::-1]
    return reversed_text

def rag_search(text:str):
    key = GEMINI_API_KEY

    input_text = text

    client = genai.Client(api_key=key)
    print("Converting user context into embeddings...")
    response = client.models.embed_content(
        model=TEXT_EMBEDDING_MODEL,
            config={'output_dimensionality': 768},
            contents=input_text
            )

    query_embedding = response.embeddings[0].values

    with Session(engine) as session:
        print("Fetching the semantic relationship...")
        result = (session.query(UserContent).join(UserVector,UserContent.id==UserVector.text_id).order_by(UserVector.embeddings.comparator.cosine_distance(query_embedding)).limit(4).all())

    context = "\n\n".join(chunk.text for chunk in result)
    print("sending to Gemini...")
    llm_response = client.models.generate_content(
        model=GEMINI_MODEL_NAME,
        contents=f"""You are a helpful assistant.
                Answer the user's question only using the provided context.
                If the answer is not present in the context, say that you don't know.

                Context:
                {context}

                Question:
                {input_text}""")
    return llm_response.text



TOOLS = {
    "calculator" : calculator,
    "word_count" : word_count,
    "reverse_text" : reverse_text,
    "rag_agent" : rag_search
}

TOOL_DESCRIPTIONS = '''
            Available tools:
            1. calculator
            Use this tool for math calculations.
            Input should be a valid math expression.
            Example: 25 * 18
            2. word_count
            Use this tool to count the number of words in a text.
            Input should be the text.
            3. reverse_text
            Use this tool to reverse a given text.
            Input should be the text.
            4. rag_agent
            Use this to tool retrieve personal information'''

