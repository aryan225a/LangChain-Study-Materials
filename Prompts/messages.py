from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI()

messages=[
    SystemMessage(content='You are a helpful assistant'),
    HumanMessage(content='Tell me about LangChain')
]

result = model.invoke(messages)

messages.append(AIMessage(content=result.content))

print(messages)

# Messages in LangChain are used to represent the conversation between the user and the AI model. 
# Each message has a role (system, human, or AI) and content. 
# The system message sets the context for the conversation, while human messages represent user input, and AI messages represent the model's responses.