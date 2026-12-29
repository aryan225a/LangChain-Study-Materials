from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence

from dotenv import load_dotenv
load_dotenv()
import os

prompt1 = PromptTemplate(
    template = "Write a joke about {topic}.",
    input_variables=["topic"]
)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

#Gemini model direct initialization
model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.5, max_tokens=1024, api_key=GEMINI_API_KEY)

parser = StrOutputParser()

prompt2 = PromptTemplate(
    template='Explain the following joke - {text}',
    input_variables=['text']
)

chain = RunnableSequence(prompt1, model, parser, prompt2, model, parser)

# Or chain = prompt1 | model | parser | prompt2 | model | parser

result = chain.invoke({"topic": "robots"})
print(result)