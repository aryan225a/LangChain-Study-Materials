from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

#OpenAI model direct initialization
llm = ChatOpenAI(model="gpt-4o", temperature=0.5, max_tokens=1024, api_key=OPENAI_API_KEY)

prompt = "Write a short story about a robot learning to love."

result = llm.invoke(prompt)
#print(result)
print(result.content)