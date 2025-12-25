# AI Agent

A Python-based AI coding agent powered by Google's Gemini API. The agent can interact with a workspace through function calls to list files, read content, execute Python scripts, and write files.

## Features

- **File Operations**: List, read, and write files in the working directory
- **Code Execution**: Run Python files with optional arguments
- **Natural Language Interface**: Interact with the agent using plain English prompts
- **Function Calling**: Leverages Gemini's function calling capabilities for structured operations

## Installation

```bash
pip install -e .
```

## Configuration

Create a `.env` file with your Gemini API key:

```
GEMINI_API_KEY=your_api_key_here
```

## Usage

```bash
python main.py "your prompt here"
python main.py "your prompt here" --verbose
```

## Example

```bash
python main.py "List all Python files and show me the calculator module"
```

Project is experimental and based on the course from boot.dev