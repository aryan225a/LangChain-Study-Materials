from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
import os
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
HUGGINGFACEHUB_API_TOKEN = os.getenv("HUGGINGFACEHUB_API_TOKEN")

prompt = "Write a short story about a robot learning to love."

#openai
openai_model = init_chat_model("gpt-4o", temperature=0.5, max_tokens=1024, api_key=OPENAI_API_KEY)
openai_result = openai_model.invoke(prompt)
#print(openai_result)
print(openai_result.content)


#gemini
gemini_model = init_chat_model("google_genai:gemini-3.7-flash", temperature=0.5, max_tokens=1024, api_key=GEMINI_API_KEY)
gemini_result = gemini_model.invoke(prompt)
#print(gemini_result)
print(gemini_result.content)


#anthropic
claude_model = init_chat_model("claude-sonnet-4-6", temperature=0.5, max_tokens=1024, api_key=ANTHROPIC_API_KEY)
claude_result = claude_model.invoke(prompt)
#print(claude_result)
print(claude_result.content)


#huggingface
huggingface_model = init_chat_model("microsoft/Phi-3-mini-4k-instruct", temperature=0.7, max_length=1024, huggingfacehub_api_token=HUGGINGFACEHUB_API_TOKEN)
huggingface_result = huggingface_model.invoke(prompt)
#print(huggingface_result)
print(huggingface_result.content)