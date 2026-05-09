# Coding Assistant Agentic Tool

This is a CLI agent tool that:

* Accepts a coding task, such as "what are the files in the calculator folder?"
* Chooses from a set of predefined functions to work on the task, for example:
* Scan the files in a directory
* Read a file's contents
* Overwrite a file's contents
* Execute the Python interpreter on a file
* Repeats those steps until the task is complete, or it fails miserably, which is possible

## Prerequisites

* Python 3.10 or newer
* uv installed on your machine
* Access to a Unix-like shell, such as bash or zsh
* A Gemini API key

## Setup

1. Clone the repository.

```bash
git clone https://github.com/Roshani-Udupa/ai-agent.git
cd ai-agent
```

2. Install uv if you do not already have it.

```bash
# Follow the official installation instructions if uv is not installed yet.
# https://docs.astral.sh/uv/getting-started/installation/
```

3. Create your local environment file from the example.

```bash
cp .env.example .env
```

4. Open `.env` and set your Gemini API key.

```bash
GEMINI_API_KEY=your_gemini_api_key_here
```

## Run the program

Install dependencies and run the CLI from the project root.

```bash
uv sync --all-extras --dev
uv run main.py "what are the files in the calculator folder?"
```

If you want extra logging while the agent runs, add `--verbose`.

```bash
uv run main.py --verbose "what are the files in the calculator folder?"
```

