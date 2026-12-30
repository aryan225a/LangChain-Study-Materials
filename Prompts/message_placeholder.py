from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

chat_template = ChatPromptTemplate([
    ('system','You are a helpful customer support agent'),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human','{query}')
])

chat_history = []

with open('chat_history.txt') as f:
    chat_history.extend(f.readlines())

print(chat_history)

prompt = chat_template.invoke({'chat_history':chat_history, 'query':'Where is my refund'})

print(prompt)

# MessagePlaceholder is a placeholder for a list of messages in a chat prompt. 
# It allows you to dynamically insert the chat history into the prompt when invoking it. 
# In this example, we read the chat history from a file and pass it to the prompt along with a new query. 
# The resulting prompt will include the system message, the chat history, and the human query.