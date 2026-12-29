from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
import os
load_dotenv()

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

#Gemini model direct initialization
llm = ChatAnthropic(model="claude-sonnet-4-6", temperature=0.5, max_tokens=1024, api_key=ANTHROPIC_API_KEY)

prompt = "Write a short story about a robot learning to love."

result = llm.invoke(prompt)
#print(result)