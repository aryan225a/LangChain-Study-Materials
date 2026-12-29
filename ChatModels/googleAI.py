from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

#Gemini model direct initialization
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.5, max_tokens=1024, api_key=GEMINI_API_KEY)

prompt = "Write a short story about a robot learning to love."

result = llm.invoke(prompt)
#print(result)
print(result.content)