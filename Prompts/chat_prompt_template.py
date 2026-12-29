from langchain_core.prompts import ChatPromptTemplate

template = ChatPromptTemplate.from_template([
    ('system', 'You are a helpful {domain} assistant.'),
    ('human', 'Explain {topic} in simple terms.')
])

prompt = template.format_prompt(domain='science', topic='quantum mechanics')
