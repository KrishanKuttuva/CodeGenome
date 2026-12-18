
# CodeGenome

### AI-Powered Codebase Understanding and Analysis

CodeGenome is an AI-powered codebase analysis tool that helps developers understand the structure, relationships, and functionality of Python repositories. By combining Abstract Syntax Tree (AST) parsing, knowledge graph construction, and locally running Large Language Models, CodeGenome transforms complex codebases into information that developers can explore through natural-language questions.

## Key Features

- **GitHub Repository Analysis:** Retrieves repository metadata, file structures, and Python source files directly from GitHub.
- **AST-Based Code Parsing:** Extracts classes, functions, methods, imports, inheritance relationships, and function calls.
- **Code Knowledge Graph:** Uses NetworkX to construct a directed graph representing structural relationships between code components.
- **Component Retrieval:** Extracts relevant source code for individual classes, functions, and methods.
- **AI-Powered Question Answering:** Uses Llama 3.2 to generate explanations and answer questions about repository architecture and implementation.
- **Local LLM Integration:** Uses Ollama to run the language model locally without depending on external LLM APIs.
- **Web Interface:** Provides a simple interface for submitting GitHub repositories and interacting with the codebase through natural-language queries.

## Architecture

CodeGenome follows a modular analysis pipeline:

1. **Repository Retrieval:** Fetches repository information and file structures using the GitHub API.
2. **Source Extraction:** Downloads Python source files for analysis.
3. **Code Parsing:** Applies Python AST parsing to identify structural components and relationships.
4. **Knowledge Graph Construction:** Represents files, classes, functions, methods, imports, calls, and inheritance as graph nodes and edges.
5. **Context Retrieval:** Identifies relevant source files using code component names and graph information.
6. **AI-Based Reasoning:** Passes the retrieved source context to Llama 3.2 to generate natural-language responses.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| FastAPI | Backend API |
| Python AST | Source-code parsing |
| NetworkX | Knowledge graph construction |
| HTTPX | GitHub API communication |
| Ollama | Local LLM execution |
| Llama 3.2 | Natural-language question answering |
| HTML, CSS, JavaScript | Frontend interface |

## Project Structure

```text
CodeGenome/
└── backend/
    ├── app/
    │   ├── api/
    │   │   ├── github.py
    │   │   └── questions.py
    │   ├── services/
    │   │   ├── github_service.py
    │   │   ├── source_service.py
    │   │   ├── code_parser.py
    │   │   ├── graph_service.py
    │   │   ├── repository_analyzer.py
    │   │   ├── code_retrieval.py
    │   │   └── llm_service.py
    │   └── main.py
    └── static/
        └── index.html
```

## Getting Started

### Prerequisites

- Python 3.10 or later
- Git
- Ollama
- Llama 3.2 model

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/KrishanKuttuva/CodeGenome.git
cd CodeGenome/backend
```

**2. Create and activate a virtual environment**

```bash
python3 -m venv venv
source venv/bin/activate
```

**3. Install dependencies**

```bash
pip install fastapi uvicorn httpx networkx ollama
```

**4. Install and configure Ollama**

Download Ollama from https://ollama.com/

Pull the model:

```bash
ollama pull llama3.2
```

**5. Start the application**

```bash
uvicorn app.main:app --reload
```

**6. Open CodeGenome**

Navigate to:

http://127.0.0.1:8000/

API documentation:

http://127.0.0.1:8000/docs

## Example Usage

Repository URL:

`https://github.com/psf/requests`

Example questions:

- Explain the architecture of this repository.
- Identify the main classes and their responsibilities.
- How are the different modules connected?
- Explain the inheritance relationships in this codebase.
- Identify the functions responsible for handling HTTP requests.

## Current Scope

CodeGenome currently focuses on Python repositories. Its analysis is based on syntactic code extraction and graph relationships, while its question-answering component uses retrieved source code as context for the local language model.

Some dynamic relationships, cross-module references, and complex runtime behaviors may not be fully resolved.

## Future Development

- Semantic code retrieval and improved context selection.
- More comprehensive dependency and relationship resolution.
- Interactive code knowledge graph visualization.
- Support for additional programming languages.
- Repository analysis caching.
- Advanced code navigation and component-level explanations.

## Author

**Krishan Kuttuva Ravikanth**

GitHub: [@KrishanKuttuva](https://github.com/KrishanKuttuva)

---

*CodeGenome — Making complex codebases easier to understand.*
