# document_qa_system
# Document Question Answering System

A simple Python CLI tool that extracts text from a PDF and answers questions using keyword-based search.

## How It Works

1. You provide a PDF file path
2. The system extracts all text from it
3. You ask questions in plain English
4. It returns the most relevant sentences based on keyword matching

## Setup

```bash
pip install -r requirements.txt
```

## Run

```bash
python qa_system.py
```

Then follow the prompts — enter your PDF path and start asking questions.

## Example

```
Enter PDF file path: report.pdf
PDF loaded. Type your questions below. Enter 'quit' to exit.

Your question: What is the main objective?

Answer:
- The main objective of this project is to improve healthcare outcomes.
- The objective was defined in the first phase of the study.
```

## Requirements

- Python 3.7+
- PyMuPDF (`fitz`)

## Notes

- Supports single PDF per session
- Keyword matching is case-insensitive
- Returns top 5 most relevant sentences by default
