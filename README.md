# English Learning Chatbot

A small English-practice app that runs on your computer. It uses simple, visible rules and local learning data; it does not need paid APIs or online AI services.

## What you can practise

- **English Conversation:** practise short everyday conversations with simple rule-based replies.
- **Grammar Correction:** check a sentence for a small set of common mistakes. It cannot find every grammar error.
- **Vocabulary Learning:** study 100 words across beginner, intermediate, and advanced levels, then answer a practice question.
- **Grammar Quiz:** take a 10-, 25-, or 50-question quiz and read explanations for the answers.
- **Daily English Sentences:** explore sentences for greetings, shopping, travel, school, work, and everyday conversations.
- **Learning Progress:** review saved activity totals, vocabulary practice, and quiz scores.

## What you need

- Windows with Python 3.12 installed. The project was tested with Python 3.12.3.
- An internet connection for the first package installation. The app itself runs locally.

## Install and run

Open PowerShell in the project folder. Create a virtual environment (a separate space for this project's Python packages):

```powershell
py -3.12 -m venv .venv
```

Install the packages:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Start the app:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Streamlit opens the app in your browser. Leave the PowerShell window open while you use it. Press **Ctrl+C** in that window to stop the app.

If `py -3.12` is not available, use `python -m venv .venv` to create the environment. If the `.venv` folder already exists, skip the environment-creation command.

## Run the tests

From the project folder, run:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

The tests check the learning rules and data, database behavior, and the Streamlit pages.

## Where the project saves progress

The app creates `database/learning_progress.db` the first time it starts. Quiz results, vocabulary practice, and completed activities are saved there, so they remain after closing the app. The database stays on this computer and is excluded from source control.

## Project map

```text
English_Learning_ChatBot/
|-- app.py                    # Streamlit pages, navigation, and app startup
|-- requirements.txt          # Python packages
|-- chatbot/
|   |-- conversation.py       # Simple conversation replies
|   |-- daily_sentences.py    # Daily-sentence data loading and filtering
|   |-- grammar.py            # Rule-based grammar corrections
|   |-- quiz.py               # Quiz loading, checking, and scoring
|   `-- vocabulary.py         # Vocabulary loading and practice choices
|-- database/
|   `-- db_manager.py         # SQLite setup and learning-progress storage
|-- data/
|   |-- daily_sentences.json  # Sentence, meaning, and situation examples
|   |-- quiz_questions.json   # Beginner grammar questions
|   `-- vocabulary.json       # Vocabulary words and examples
`-- tests/                    # Unit and app integration tests
```

The Python files contain the app's actions, the JSON files hold its learning content, and SQLite remembers learning activity. The grammar checker and conversation replies use simple rules, so they are beginner tools rather than complete grammar or AI systems.

NLTK is included in `requirements.txt` as a free local language toolkit, but the current app's simple rules do not need it.

## Docker Installation and Usage

The English Learning Chatbot is containerized using Docker and is available on Docker Hub.

### Prerequisites

- Docker Desktop installed and running.

### Pull the Docker Image

```bash
docker pull harinisri2006/english-learning-chatbot:latest
```

### Run the Application

```bash
docker run -d -p 127.0.0.1:8501:8501 --name english-chatbot -v english-chatbot-data:/app/storage -e DATABASE_PATH=/app/storage/learning_progress.db harinisri2006/english-learning-chatbot:latest
```

Open the application in your browser:

http://localhost:8501

### Persistent Data Storage

The application uses SQLite and Docker volumes to preserve learning progress, vocabulary practice and quiz results even when the container is removed and recreated.

### Build the Docker Image from Source

```bash
docker build -t english-learning-chatbot:1.1 .
```

### Stop the Application

```bash
docker stop english-chatbot
```

### Restart the Application

```bash
docker start english-chatbot
```

### Docker Hub

- Repository: https://hub.docker.com/r/harinisri2006/english-learning-chatbot
- Available tags: `1.1`, `latest`

### Benefits of Docker Packaging

- No manual Python installation required.
- Automatic dependency setup.
- Consistent application environment.
- Persistent learning progress.
- Easy distribution and deployment.
## CI/CD Pipeline

This project uses GitHub Actions to automate application testing, Docker image building and publication to Docker Hub.

### Pipeline Workflow

1. Developer pushes source code changes to GitHub.
2. GitHub Actions automatically triggers the workflow.
3. Python 3.11 and Python 3.12 environments are configured.
4. Application dependencies are installed.
5. All 31 automated test cases are executed in each environment.
6. If all tests pass, the delivery job builds the Docker image for eligible main-branch runs.
7. The Docker image is automatically published to Docker Hub.

### Continuous Integration (CI)

- Automated testing using pytest.
- Multiple Python version compatibility testing.
- Application integration testing.
- Database and learning module validation.
- Failed tests prevent Docker image publication.

### Continuous Delivery (CD)

- Secure Docker Hub authentication using GitHub Secrets.
- Automated Docker image building.
- Automatic image tagging using `latest` and Git commit SHA.
- Automated image publication to Docker Hub.

### Pipeline Triggers

- Push to the main branch.
- Pull requests targeting the main branch (testing only).
- Manual workflow execution.

### Workflow Configuration

`.github/workflows/ci-cd.yml`

### Security

Docker Hub credentials are securely stored using GitHub Actions Secrets:

- `DOCKERHUB_USERNAME`
- `DOCKERHUB_TOKEN`

No authentication credentials are stored in the source code.

### Pipeline Status

The pipeline execution status can be monitored in the Actions tab of the GitHub repository.

### Docker Hub Repository

https://hub.docker.com/r/harinisri2006/english-learning-chatbot