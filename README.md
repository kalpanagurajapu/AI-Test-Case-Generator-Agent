
# AI Test Case Generator Agent

## Project Overview

The AI Test Case Generator Agent is a web application that converts plain-language software requirements into structured manual test cases using a local Large Language Model.

## Features

- Software requirement input
- AI requirement analysis
- Positive test scenarios
- Negative test scenarios
- Edge-case scenarios
- Test steps and test data
- Expected results
- High, Medium and Low priority
- Edit and delete test cases
- SQLite test case history
- CSV export

## Technology Stack

- Python 3.13
- Streamlit
- Ollama
- Llama 3.2:3B
- LangChain
- SQLite
- Pandas

## Project Structure

ai-test-case-generator-agent/
- app.py
- agent.py
- test_case_generator.py
- prompts.py
- database.py
- export_utils.py
- requirements.txt
- README.md
- .gitignore

## Installation

1. Clone the repository.

2. Create a virtual environment:

   python -m venv venv

3. Activate the environment:

   Windows PowerShell:

   .\venv\Scripts\Activate.ps1

4. Install dependencies:

   pip install -r requirements.txt

5. Install Ollama and download the model:

   ollama pull llama3.2:3b

6. Start the application:

   streamlit run app.py

## How It Works

1. User enters a software requirement.
2. AI agent analyzes the requirement.
3. The local LLM generates relevant test scenarios.
4. Python validates the JSON response.
5. Users review, edit and delete test cases.
6. Results can be saved in SQLite.
7. Test cases can be exported as CSV.

## Database

SQLite stores previous requirements and generated test cases.

## Important Note

AI-generated test cases should be reviewed by a human tester before actual software testing.

## Internship

Developed as part of the XpertChamps AI Engineering Internship.

## Author

AI Engineering Internship Project
