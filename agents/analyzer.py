from langchain_google_genai import GoogleGenerativeAI
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory
from langchain.prompts import PromptTemplate

from prompts.analyzer_prompt import ANALYZER_PROMPT

def create_analyzer_agent():
    """
    Creates an agent that analyzes the user's music taste.
    """
    llm = GoogleGenerativeAI(model="gemini-pro")
    prompt = PromptTemplate(
        input_variables=["chat_history", "input"],
        template=ANALYZER_PROMPT
    )
    memory = ConversationBufferMemory(memory_key="chat_history")
    chain = ConversationChain(llm=llm, prompt=prompt, memory=memory)
    return chain
