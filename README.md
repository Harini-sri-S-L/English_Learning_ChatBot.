
# RAG-Powered English Learning Chatbot

![Python](https://img.shields.io/badge/Python-3.11%20%7C%203.12-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?logo=streamlit&logoColor=white)
![Gemini](https://img.shields.io/badge/Google-Gemini-4285F4)
![Qdrant](https://img.shields.io/badge/Qdrant-Vector%20Database-DC244C)
![RAG](https://img.shields.io/badge/AI-RAG-8B5CF6)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?logo=sqlite)
![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-CI%2FCD-2088FF?logo=githubactions&logoColor=white)
![Render](https://img.shields.io/badge/Render-Deployed-46E3B7)
![Tests](https://img.shields.io/badge/Automated%20Tests-49%20Passed-success)

## Project Overview

The English Learning Chatbot is an AI-powered educational web application designed to help students improve their English language skills through interactive learning modules.

The application combines traditional rule-based Natural Language Processing (NLP) with Retrieval-Augmented Generation (RAG), semantic search, vector embeddings, and Google's Gemini large language model.

It provides beginner-friendly English explanations, grammar correction, vocabulary practice, quizzes, everyday conversations, and learning-progress tracking.

The application is containerized using Docker and deployed on Render through an automated GitHub Actions CI/CD pipeline.

## Live Demo

- **Live Application:** https://english-learning-chatbot-latest.onrender.com
- **GitHub Repository:** https://github.com/Harini-sri-S-L/English_Learning_ChatBot.
- **Docker Hub:** https://hub.docker.com/r/harinisri2006/english-learning-chatbot

> The application uses Render's free-tier hosting. The first request after inactivity may take longer because of a cold start.

## Features

| Module | Description |
|---|---|
| English Conversation | Practise everyday conversations using rule-based responses. |
| Grammar Correction | Identify and correct a supported set of common grammatical mistakes. |
| Vocabulary Learning | Learn 100 words across beginner, intermediate, and advanced levels. |
| Grammar Quiz | Take 10-, 25-, or 50-question quizzes with answer explanations. |
| Daily English Sentences | Learn useful sentences for travel, shopping, school, work, and everyday situations. |
| Learning Progress | Track completed activities, vocabulary practice, and quiz scores. |
| AI English Tutor | Generate context-based English explanations using RAG, Gemini, and Qdrant Cloud. |

## AI English Tutor

The AI English Tutor is the generative AI module of the application.

It retrieves relevant English learning materials from a cloud vector database and provides them to Gemini to generate context-based answers.

### Capabilities

- Beginner-friendly grammar explanations.
- English tense explanations with examples.
- Grammar mistake identification and correction.
- Vocabulary assistance.
- Preposition explanations.
- Semantic knowledge retrieval.
- Retrieved learning sources and similarity scores.
- Session-based chat history.
- Clear chat functionality.
- English-learning-focused responses.
- Graceful API error handling.

### Example Questions

- What is simple past tense?
- What is present perfect tense?
- Why is "She go to school" incorrect?
- What is the difference between in, on, and at?
- What is a synonym? Give examples.

## Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| User Interface | Streamlit |
| NLP Toolkit | NLTK |
| Traditional Database | SQLite |
| AI Architecture | Retrieval-Augmented Generation (RAG) |
| Large Language Model | Google Gemini |
| Generation Model | gemini-3.1-flash-lite |
| Embedding Model | All MiniLM L6 v2 |
| Vector Database | Qdrant Cloud |
| Similarity Metric | Cosine Similarity |
| Knowledge Base | Markdown |
| Data Storage | JSON and SQLite |
| API Configuration | python-dotenv |
| Automated Testing | Unittest, Pytest, Mock |
| Version Control | Git |
| Source Code Hosting | GitHub |
| Containerization | Docker |
| Container Registry | Docker Hub |
| CI/CD | GitHub Actions |
| Cloud Hosting | Render |

## System Architecture

```mermaid
flowchart TD
    A[Student] --> B[Streamlit User Interface]
    B --> C{Select Learning Module}
    C --> D[Rule-Based Learning Modules]
    C --> E[AI English Tutor]
    D --> F[Python Learning Logic]
    F --> G[JSON Learning Data]
    F --> H[SQLite Database]
    E --> I[RAG Pipeline]
    I --> J[Qdrant Cloud Inference]
    J --> K[Vector Similarity Search]
    K --> L[Retrieve Top 3 Knowledge Chunks]
    L --> M[Context Builder]
    M --> N[Google Gemini API]
    N --> O[AI-Generated Answer]
    O --> P[Answer and Retrieved Sources]
    P --> B
    F --> B
```

## Retrieval-Augmented Generation Architecture

RAG combines information retrieval with large language model generation.

Instead of relying entirely on the language model's internal knowledge, the AI English Tutor retrieves relevant learning content before generating an answer.

### Knowledge Base Ingestion

```mermaid
flowchart TD
    A[Markdown Knowledge Base] --> B[Document Loader]
    B --> C[Text Chunker]
    C --> D[Token Length Validation]
    D --> E[Cloud Embedding Model]
    E --> F[384-Dimensional Vectors]
    F --> G[Qdrant Cloud]
    G --> H[english_knowledge Collection]
```

### Question Answering Pipeline

```mermaid
flowchart TD
    A[Student Question] --> B[Query Embedding]
    B --> C[Qdrant Semantic Search]
    C --> D[Top 3 Relevant Chunks]
    D --> E[Context Builder]
    E --> F[Question and Retrieved Context]
    F --> G[Gemini API]
    G --> H[Generated English Explanation]
    H --> I[Streamlit Chat Interface]
    D --> J[Retrieved Learning Sources]
    J --> I
```

## Knowledge Base

The application uses five original Markdown documents containing structured English learning materials.

| Document | Content |
|---|---|
| tenses.md | English tenses, structures, and examples |
| grammar_rules.md | Common English grammar rules |
| prepositions.md | Preposition usage and examples |
| vocabulary.md | Vocabulary concepts and word usage |
| common_mistakes.md | Common English mistakes and corrections |

### Vector Database Configuration

| Parameter | Value |
|---|---|
| Provider | Qdrant Cloud |
| Collection | english_knowledge |
| Knowledge Documents | 5 |
| Total Knowledge Chunks | 151 |
| Stored Vectors | 151 |
| Vector Dimensions | 384 |
| Distance Metric | Cosine Similarity |
| Embedding Model | sentence-transformers/all-minilm-l6-v2 |
| Retrieved Chunks per Query | 3 |
| Model Token Limit | 256 |
| Maximum Validated Chunk Tokens | 138 |
| Oversized Chunks | 0 |

The same embedding model is used for knowledge ingestion and student questions.

## Project Structure

```text
English_Learning_ChatBot/
|
|-- .github/
|   `-- workflows/
|       `-- ci-cd.yml
|
|-- chatbot/
|   |-- conversation.py
|   |-- daily_sentences.py
|   |-- grammar.py
|   |-- quiz.py
|   `-- vocabulary.py
|
|-- database/
|   `-- db_manager.py
|
|-- data/
|   |-- daily_sentences.json
|   |-- quiz_questions.json
|   `-- vocabulary.json
|
|-- knowledge_base/
|   |-- common_mistakes.md
|   |-- grammar_rules.md
|   |-- prepositions.md
|   |-- tenses.md
|   `-- vocabulary.md
|
|-- rag/
|   |-- __init__.py
|   |-- check_connection.py
|   |-- check_gemini.py
|   |-- chunker.py
|   |-- create_collection.py
|   |-- document_loader.py
|   |-- embeddings.py
|   |-- generator.py
|   |-- ingest.py
|   |-- rag_pipeline.py
|   |-- retriever.py
|   |-- tutor_ui.py
|   `-- validate_chunks.py
|
|-- tests/
|   `-- test_rag.py
|       (alongside existing test files)
|
|-- app.py
|-- requirements.txt
|-- Dockerfile
|-- .dockerignore
|-- .gitignore
`-- README.md
```

## Local Installation

### Prerequisites

- Python 3.11 or Python 3.12
- Git
- Internet connection for dependency installation
- Qdrant Cloud account for the AI English Tutor
- Google Gemini API key for the AI English Tutor

The original six learning modules do not require Gemini or Qdrant API calls.

### 1. Clone the Repository

```bash
git clone https://github.com/Harini-sri-S-L/English_Learning_ChatBot..git
cd English_Learning_ChatBot.
```

### 2. Create a Virtual Environment

For Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

For Linux or macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root.

```env
QDRANT_URL=your_qdrant_cluster_url
QDRANT_API_KEY=your_qdrant_api_key
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.1-flash-lite
```

Replace the placeholder values with your own credentials.

Never commit the `.env` file or actual API keys to GitHub.

### 5. Initialize the Vector Database

These steps are required when configuring a new Qdrant cluster.

Verify the Qdrant connection:

```bash
python -m rag.check_connection
```

Create the vector collection:

```bash
python -m rag.create_collection
```

Validate knowledge chunks:

```bash
python -m rag.validate_chunks
```

Upload the knowledge base:

```bash
python -m rag.ingest
```

Verify Gemini connectivity:

```bash
python -m rag.check_gemini
```

Test the RAG pipeline:

```bash
python -m rag.rag_pipeline
```

If the collection already contains the required knowledge vectors, ingestion does not need to be repeated for normal application usage.

### 6. Run the Application

```bash
python -m streamlit run app.py
```

Open the application at:

http://localhost:8501

## Docker Installation and Usage

The application is available as a container image on Docker Hub.

### Pull the Docker Image

```bash
docker pull harinisri2006/english-learning-chatbot:latest
```

### Run the Application

Create a local `.env` file containing your RAG configuration.

```bash
docker run -d -p 127.0.0.1:8501:8501 --name english-chatbot --env-file .env -v english-chatbot-data:/app/storage -e DATABASE_PATH=/app/storage/learning_progress.db harinisri2006/english-learning-chatbot:latest
```

Open:

http://localhost:8501

### Build the Docker Image from Source

```bash
docker build -t english-learning-chatbot:latest .
```

### Stop the Application

```bash
docker stop english-chatbot
```

### Restart the Application

```bash
docker start english-chatbot
```

### Persistent Data Storage

The Docker volume preserves SQLite learning-progress data when the container is removed and recreated with the same volume.

Qdrant knowledge vectors are stored separately in Qdrant Cloud.

### Docker Hub Repository

https://hub.docker.com/r/harinisri2006/english-learning-chatbot

The CI/CD pipeline publishes the `latest` tag and a Git commit SHA-specific tag.

## CI/CD Pipeline

GitHub Actions automates application testing, Docker image publication, and Render deployment.

```mermaid
flowchart TD
    A[Developer Updates Code] --> B[Push to GitHub]
    B --> C[GitHub Actions]
    C --> D[Python 3.11 Tests]
    C --> E[Python 3.12 Tests]
    D --> F{Both Test Jobs Pass?}
    E --> F
    F -->|No| G[Stop Deployment]
    F -->|Yes| H[Build Docker Image]
    H --> I[Publish to Docker Hub]
    I --> J[Trigger Render Deploy Hook]
    J --> K[Deploy Updated Application]
    K --> L[Live Website]
```

### Continuous Integration

- Automatic dependency installation.
- Python 3.11 and Python 3.12 testing.
- Automated testing using pytest.
- Learning module and database validation.
- RAG component testing.
- Mocked Gemini and Qdrant API responses.
- Failed tests prevent image publication.

### Continuous Delivery and Deployment

- Secure Docker Hub authentication.
- Automated Docker image building.
- Automatic image tagging.
- Docker Hub publication.
- Automatic Render deployment through a deploy hook.

### Workflow Triggers

- Push to the main branch.
- Pull requests targeting the main branch.
- Manual workflow execution.

Pull requests run tests without publishing a Docker image.

### Workflow Configuration

`.github/workflows/ci-cd.yml`

## Cloud Deployment

The application is hosted on Render using the Docker image published to Docker Hub.

### Deployment Configuration

| Parameter | Value |
|---|---|
| Hosting Provider | Render |
| Deployment Type | Docker Image |
| Container Registry | Docker Hub |
| Application Port | 8501 |
| Health Check | /_stcore/health |
| Deployment Trigger | GitHub Actions Deploy Hook |

### Render Environment Variables

| Variable | Purpose |
|---|---|
| QDRANT_URL | Qdrant Cloud endpoint |
| QDRANT_API_KEY | Qdrant authentication |
| GEMINI_API_KEY | Gemini authentication |
| GEMINI_MODEL | Gemini generation model |
| OPENBLAS_NUM_THREADS | Numerical library thread limit |
| OMP_NUM_THREADS | OpenMP thread limit |
| MKL_NUM_THREADS | MKL thread limit |

The numerical library thread limits are configured as `1` in the deployed environment.

## Automated Testing

The application contains 49 automated tests.

### Test Results

| Test Category | Passed |
|---|---:|
| Original Application Tests | 31/31 |
| RAG Document Loader | 2/2 |
| RAG Text Chunker | 4/4 |
| RAG Retriever | 2/2 |
| Gemini Generator | 5/5 |
| RAG Pipeline | 5/5 |
| Total Automated Tests | 49/49 |

### Run All Tests

```bash
python -m unittest discover -s tests -v
```

Alternatively, with pytest installed:

```bash
python -m pytest tests/ -v
```

### Run RAG Tests Only

```bash
python -m unittest discover -s tests -p "test_rag.py" -v
```

RAG automated tests use mocked external API responses. They do not require live Gemini or Qdrant credentials and do not consume API quota.

### Manual and Live Testing

| Testing Stage | Result |
|---|---|
| Local AI English Tutor Manual Tests | 8/8 Passed |
| Existing Automated Tests | 31/31 Passed |
| RAG Automated Tests | 18/18 Passed |
| Live Deployment Tests | 7/7 Passed |

The recorded results represent the tested scenarios, not exhaustive application or AI accuracy coverage.

## Database Management

### SQLite

SQLite stores:

- Learning activity records.
- Vocabulary practice results.
- Grammar quiz scores.
- Learning-progress information.

The default database path is:

`database/learning_progress.db`

A custom database path can be configured using `DATABASE_PATH`.

### Qdrant Cloud

Qdrant stores:

- English learning knowledge vectors.
- Document source filenames.
- Topic headings.
- Knowledge chunk text.
- Chunk metadata.

Qdrant supports semantic similarity search for the AI English Tutor.

## Security

The project uses environment variables to protect external service credentials.

### Local Security

- `.env` is excluded from Git.
- `.env` is excluded from Docker build contexts.
- Local database files are excluded from source control.
- API credentials are loaded through environment variables.

### GitHub Actions Secrets

- `DOCKERHUB_USERNAME`
- `DOCKERHUB_TOKEN`
- `RENDER_DEPLOY_HOOK`

### Production Security

Gemini and Qdrant credentials are configured in Render's environment variables rather than being embedded in the Docker image.

Students should avoid submitting personal or sensitive information because AI Tutor questions are processed by external AI services.

## Known Limitations

- Render free-tier hosting may introduce cold-start delays.
- Gemini and Qdrant usage is subject to service quotas and availability.
- AI-generated explanations may occasionally contain inaccuracies.
- Retrieved sources indicate search results, not guaranteed citations for every generated claim.
- The knowledge base contains a limited set of English learning materials.
- Traditional grammar correction supports a limited set of rules.
- Chat history is session-based and is not passed to Gemini as conversational memory.
- SQLite data on Render's ephemeral filesystem may reset after restarts or redeployments.
- User authentication and isolated learning profiles are not implemented.
- Application-level API rate limiting is not currently implemented.

## Future Enhancements

- Context-aware conversational memory.
- User authentication and personalized profiles.
- Persistent cloud database integration.
- Adaptive English learning recommendations.
- Speech recognition and pronunciation assessment.
- Text-to-speech integration.
- Expanded English knowledge base.
- Improved retrieval relevance and RAG evaluation.
- API rate limiting and usage monitoring.
- Multilingual learning assistance.

## Project Status

The planned seven-module application has been implemented, tested, containerized, and deployed successfully.

- 7 learning modules
- 5 knowledge base documents
- 151 vector embeddings
- 384-dimensional vectors
- 49 passing automated tests
- 8 passing local manual tests
- 7 passing live deployment tests
- Automated CI/CD pipeline
- Live cloud deployment

## Author

**Harini Sri S L**

GitHub: https://github.com/Harini-sri-S-L

## Acknowledgements

- Python
- Streamlit
- Google Gemini
- Qdrant Cloud
- Hugging Face
- Sentence Transformers
- NLTK
- Docker
- GitHub Actions
- Render

---

Developed as an educational AI application demonstrating NLP, Generative AI, Retrieval-Augmented Generation, vector databases, automated testing, containerization, and cloud deployment.
