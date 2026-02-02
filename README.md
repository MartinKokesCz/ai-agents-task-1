# AI Agent Task 1 - LLM Tool Runner

This project demonstrates a simple Python AI agent that utilizes the OpenAI API and Function Calling. The script can call the LLM, recognize the need for a calculation, perform it locally in Python, and return the result to the model.

## Prerequisites

To run this project, you only need two things:

1.  **Installed `uv` tool** (a modern and fast Python project manager).
2.  **OpenAI API Key**.

## Installation and Execution

### 1. Install `uv`

If you don't have `uv` yet, install it with a single command (works on macOS and Linux):

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

*(For Windows: `powershell -c "irm https://astral.sh/uv/install.ps1 | iex"`)*

### 2. Set up API Key

Create a `.env` file by copying the example file:

```bash
cp .env.example .env
```

Open the `.env` file and insert your key:

```ini
OPENAI_API_KEY=sk-your-api-key...
```

### 3. Run

Thanks to `uv`, you don't need to manually install anything (`pip install` is not needed). `uv` reads the dependencies directly from the beginning of the script, creates an isolated environment, and runs the script.

Just run:

```bash
uv run llm_tool_runner.py
```

### How it works?

The script contains a special header that `uv` reads:

```python
# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "openai",
#     "python-dotenv",
# ]
# ///
```

This ensures reproducible and hassle-free execution anywhere `uv` is installed.