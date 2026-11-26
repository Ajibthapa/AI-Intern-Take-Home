# AI Intern – Pre-Hiring Take-Home Assignment

**Role:** AI Intern  
**Project:** Python Data Cleaning, API Integration, and AI/RAG Concepts

## Project Overview

This project was developed as part of the AI Intern pre-hiring take-home assignment. It demonstrates basic Python programming, text preprocessing, REST API integration, error handling, and an understanding of prompt engineering, Retrieval-Augmented Generation (RAG), and AI safety.

## Project Structure

```text
AI-Intern-Take-Home/
│
├── data/
│   ├── support_tickets.json
│   └── cleaned_tickets.json
│
├── task1_nlp_cleaner.py
├── task2_api_client.py
├── ANSWERS.md
├── README.md
├── requirements.txt
└── .gitignore
```

The `.venv/` directory contains the local Python virtual environment and is excluded from Git.

## Technologies Used

- Python 3
- Requests
- JSON
- Regular Expressions (`re`)
- Python Logging
- Git and GitHub

## Environment Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI-Intern-Take-Home
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Linux/macOS:**

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Running the Scripts

### Part 1: Python Data Cleaning and Basic NLP

Run:

```bash
python task1_nlp_cleaner.py
```

This script:

- Removes duplicate tickets based on ticket ID.
- Filters out missing and empty queries.
- Removes HTML tags and unnecessary whitespace.
- Converts text to lowercase.
- Tokenizes text and removes common English stop words.
- Calculates ticket counts by category.
- Displays the five most frequent keywords.
- Saves cleaned and tokenized records to `data/cleaned_tickets.json`.

### Part 2: Public API Integration

Run:

```bash
python task2_api_client.py
```

This script:

- Sends a GET request to the JSONPlaceholder API.
- Uses a 10-second request timeout.
- Retrieves and processes the first five posts.
- Extracts document ID, title, content, and word count.
- Handles timeout, connection, HTTP, and response errors.
- Uses two mock documents as fallback data when the request fails.

**API endpoint:**

https://jsonplaceholder.typicode.com/posts

No API key is required.

## Part 3: Prompt Engineering, RAG and AI Safety

The written responses are available in `ANSWERS.md`.

They cover:

- Grounded HR FAQ prompting and hallucination control.
- Temperature and top_p.
- RAG document chunking and overlap.
- Prompt injection attacks and defensive measures.

## Assumptions and Challenges

- Duplicate tickets are identified using `ticket_id`, keeping the first occurrence.
- Tickets with missing, empty, or whitespace-only queries are considered invalid.
- HTML tags are removed before text preprocessing.
- A predefined English stop-word list is used for basic NLP preprocessing.
- The API client uses a public sample API and does not require authentication.
- If the API request fails or returns an unexpected response, the script provides fallback documents.
- The virtual environment is kept separate from the submitted source code.

One challenge during environment setup was PowerShell's script execution restriction when activating the virtual environment. This was resolved by temporarily allowing script execution in the current terminal session.

## Output Files

After running Part 1:

`data/cleaned_tickets.json`

This file contains the cleaned ticket records along with their processed tokens.

## Author

**Ajib Astani Magar**

AI Intern – Pre-Hiring Take-Home Assignment