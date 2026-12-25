
# 🧠 Topic Explainer AI

A beginner-friendly AI-powered learning application built using Python, Streamlit, LangChain, and Google Gemini.

The application explains any topic according to the user's knowledge level and demonstrates the difference between LangChain and direct Gemini API development.

## Features

- Explain any topic using AI.
- Beginner, Intermediate, and Advanced difficulty levels.
- Simple explanations and key points.
- Real-world examples.
- LangChain and direct Gemini API implementations.
- Compare both approaches.
- Download generated explanations.
- Secure API key management.

## Tech Stack

- Python
- Streamlit
- LangChain
- Google Gemini API
- Python-dotenv

## Application Workflow

User Input → Prompt Template → Gemini Model → Output Parser → Generated Explanation

## Project Structure

```text
topic-explainer-ai/
├── app.py
├── chains.py
├── direct_api.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd topic-explainer-ai
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the API key

Create a `.env` file using `.env.example` as a reference.

```env
GOOGLE_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-2.5-flash
```

Get your API key from Google AI Studio.

### 6. Run the application

```bash
streamlit run app.py
```

## LangChain Implementation

The application combines three components using LangChain Expression Language:

```python
chain = prompt | model | output_parser
```

- **Prompt:** Creates reusable instructions.
- **Model:** Generates a response using Gemini.
- **Output Parser:** Extracts the response as a string.

## Direct API vs. LangChain

| Direct Gemini API | LangChain |
|---|---|
| Manually formats prompts | Reusable prompt templates |
| Calls Gemini directly | Standardized model interface |
| Manually extracts responses | Reusable output parsers |
| Fewer abstractions | Easier to compose workflows |

Both implementations use the same model and prompt. Response quality is not guaranteed to be identical.

## Learning Outcomes

- Understanding LangChain abstractions.
- Creating dynamic prompt templates.
- Connecting Google Gemini with LangChain.
- Using output parsers.
- Building reusable chains with LCEL.
- Comparing framework-based and direct API development.

## Future Improvements

- Conversation history.
- Structured JSON output.
- Quiz generation.
- Streaming responses.
- Multiple language support.
- Additional AI model providers.

## Day 18 — AI Engineering Challenge

Learned the fundamentals of LangChain by rebuilding a topic explainer using prompts, models, output parsers, and runnable chains.

