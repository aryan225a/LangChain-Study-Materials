from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
 
load_dotenv()

prompt = PromptTemplate(
    template="Generate 5 interesting facts about {topic}",
    input_variables=["topic"]
)

model = init_chat_model("google_genai:gemini-3.7-flash", temperature=0.5, max_tokens=1024, api_key=os.getenv("GEMINI_API_KEY"))

parser = StrOutputParser()

chain = prompt | model | parser

result = chain.invoke({"topic": "Space"})

print(result)

chain.get_graph().print_ascii()