# LangChain Study Materials

![Work in Progress](https://img.shields.io/badge/Status-Work%20in%20Progress-green?style=for-the-badge)

**Exploring LangChain through code, implementations, and experimentation.**

A growing collection of Python implementations, code examples, and experiments covering the **LangChain framework and its ecosystem**.

This repository documents my learning journey through LangChain, exploring its core abstractions, different LLM integrations, and tools used in building LLM-powered applications. The focus is on understanding individual components through practical implementations and experimenting with how they work together, with new concepts, implementations, and experiments being added progressively.

## What's Inside?

### 1. Core Components

- **Chains:** Exploring different chain types, including Simple, Sequential, Parallel, and Conditional Chains, and understanding how multiple operations can be composed.
- **Chat Models:** Integrating different LLM providers such as OpenAI, Google Gemini, Anthropic, and Hugging Face.
- **Prompt Templates:** Working with PromptTemplate, ChatPromptTemplate, message placeholders, and conversational history.
- **Output Parsers:** Exploring String, JSON, Pydantic, and other output parsing techniques to handle model responses.
- **Structured Outputs:** Generating structured and schema-based responses from LLMs.
- **Document Loaders:** Loading and processing data from PDFs, text files, CSVs, directories, and web sources.
- **Embedding Models:** Understanding text embeddings and their implementation using OpenAI and Hugging Face models.
- **Text Splitters:** Exploring different text-splitting strategies, including length-based, structure-based, and semantic splitting.

### 2. LCEL & Runnables

Exploring **LangChain Expression Language (LCEL)** and its compositional approach to building and executing chains.

Implementations include:

- RunnableSequence
- RunnableParallel
- RunnableLambda
- RunnableBranch
- RunnablePassthrough

### 3. Integrations & Tools

Experimenting with different providers, libraries, and external services within the LangChain ecosystem.

- **LLM Providers:** OpenAI, Google Gemini, Anthropic, AWS Bedrock, and OpenRouter.
- **Open-Source Models:** Hugging Face and its model ecosystem.
- **Web Crawling:** Firecrawl and Playwright for extracting web content.
- **Document Processing:** PyPDF and BeautifulSoup.
- **Application Development:** Streamlit and related utilities.

## Tech Stack

`Python` `LangChain` `LangChain Core` `LCEL` `OpenAI` `Google Gemini` `Anthropic` `Hugging Face` `AWS Bedrock` `OpenRouter` `Firecrawl` `Playwright` `Streamlit`

## Repository Structure

The materials are organized into separate directories based on the LangChain components and concepts being explored. Each module contains individual Python scripts with practical implementations and experiments.

```text
LangChain-Study-Materials/
│
├── Chains/
├── ChatModels/
├── DocumentLoaders/
├── EmbeddingModels/
├── OutputParsers/
├── Prompts/
├── Runnables/
├── StructuredOutput/
├── TextSplitters/
├── WebCrawlers/
│
├── basic_chatbot.py
├── requirements.txt
├── .gitignore
└── README.md
```

### Learning Resources

This repository is built through continuous learning, research, and hands-on experimentation using various learning resources, including official documentation, technical blogs, tutorials, and educational videos.

Some of the primary resources I have referred to include:

- [Official LangChain Documentation](https://python.langchain.com/docs/)
- [CampusX YouTube Channel](https://www.youtube.com/@campusx-official) — Videos and playlists

Additional resources will be acknowledged here as the repository evolves.


## Getting Started

### Prerequisites

- Python 3.10 or higher
- pip package manager
- API keys for the respective LLM providers, wherever required

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/LangChain-Study-Materials.git
cd LangChain-Study-Materials
```

**2. Create a virtual environment**

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\\Scripts\\activate
```

On Linux/macOS:

```bash
source venv/bin/activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure environment variables**

Create a `.env` file in the root directory and add the API keys required by the respective implementations.

```env
OPENAI_API_KEY=your_api_key
GOOGLE_API_KEY=your_api_key
ANTHROPIC_API_KEY=your_api_key
```

Only configure the credentials needed for the examples you intend to run. Some integrations may require additional provider-specific setup.

## Repository Status

**Ongoing — Work in Progress**

This repository is an evolving collection of learning materials. The current implementations cover various fundamental and intermediate LangChain concepts, but the exploration of the framework is still ongoing.

More concepts, implementations, integrations, and experiments will be added progressively as I continue learning and exploring the broader LangChain ecosystem.

The examples are primarily maintained for educational purposes, hands-on experimentation, revision, and future reference.

---

**Learn. Implement. Experiment. Repeat.**
