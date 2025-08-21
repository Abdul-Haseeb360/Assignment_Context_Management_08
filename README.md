# Context Management Assignment

## Overview

This project demonstrates context management in Python using agentic AI tools. It showcases how to structure and retrieve contextual information for different domains (library books, student profiles, and bank accounts) using agents, context wrappers, and function tools. The assignment leverages the `openai-agents` library and integrates with the Gemini API for advanced conversational capabilities.

## Features

- **Library Book Management:** Retrieve details about library books using an agent.
- **Student Profile Management:** Access student profile information through an agent.
- **Bank Account Management:** Obtain bank account details via an agent.
- **Context Wrapping:** Uses `RunContextWrapper` to pass and manage context objects.
- **Async Execution:** All agents and tools are executed asynchronously for efficiency.
- **Gemini API Integration:** Connects to Google's Gemini API using OpenAI-compatible endpoints.

## Project Structure

```
.
├── bank_account.py         # Bank account context agent
├── connection.py           # API connection and configuration
├── library.py              # Library book context agent
├── student_profile.py      # Student profile context agent
├── .env                    # Environment variables (API keys)
├── pyproject.toml          # Project dependencies and metadata
├── README.md               # Project documentation
└── ...
```

## Setup Instructions

1. **Clone the Repository**
   ```sh
   git clone (https://github.com/Abdul-Haseeb360/Assignment_Context_Management_08.git)

   cd Context Mangment
   ```

2. **Install Python 3.13**
   Ensure you are using Python 3.13 as specified in `.python-version`.

3. **Install Dependencies**
   ```sh
   pip install -r requirements.txt
   ```
   Or use the dependencies listed in `pyproject.toml`.

4. **Configure Environment Variables**
   - Add your Gemini API key to the `.env` file:
     ```
     GEMINI_API_KEY = <your-gemini-api-key>
     ```

## Usage

Run any of the context agent scripts to see context management in action:

```sh
python library.py
python student_profile.py
python bank_account.py
```

Each script will output the relevant context details using the configured agent.

## Technologies Used

- openai-agents
- python-dotenv
- rich
- pydantic
- Gemini API (OpenAI-compatible endpoint)

## License

This project is for educational purposes.

## Author

Abdul Haseeb Shaikh