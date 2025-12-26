# Data Analysis Agents

A CrewAI-based data analysis project that uses AI agents to analyze datasets.

## Features

- **Dataset Preview Tool**: Preview CSV datasets with formatted table output
- **CrewAI Agent**: Intelligent agent powered by Ollama (llama3.2) for data analysis
- **Simple Architecture**: Clean separation of tools, agents, tasks, and crew orchestration

## Project Structure

```
project/
├── tools.py      # Dataset preview tool
├── agents.py     # CrewAI agent definitions
├── task.py       # Task definitions
└── crew.py       # Crew orchestration

data/
└── Mental_Health_and_Social_Media_Balance_Dataset.csv
```

## Requirements

- Python 3.11+
- CrewAI
- LiteLLM
- Ollama (with llama3.2 model installed)

## Installation

1. Install dependencies:
```bash
pip install crewai litellm
```

2. Install Ollama and pull the model:
```bash
ollama pull llama3.2
```

## Usage

Run the crew to preview a dataset:

```bash
python3 -m project.crew
```

Or use the crew module programmatically:

```python
from project.crew import run_preview

result = run_preview("data/your_dataset.csv")
print(result)
```

## License

MIT

