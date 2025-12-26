from __future__ import annotations

"""Agent definitions for the CrewAI data analysis project."""

from crewai import Agent, LLM

from .tools import TOOLS


def create_data_agent() -> Agent:
    """Build the primary dataset analysis agent."""
    llm = LLM(model="ollama/llama3.2:latest")
    system_template = (
        "You are {role}. {backstory}\n"
        "Goal: {goal}\n"
        "TOOLS POLICY: Call dataset_preview at most once. After receiving the"
        " output, stop using tools and craft the final summary."
        "\n{{ .System }}"
    )
    prompt_template = (
        "{{ .Prompt }}\n\n"
        "Execution flow:\n"
        "1. Use dataset_preview one time to view the sample.\n"
        "2. Extract notable patterns from that single output.\n"
        "3. Immediately provide the final answer (no more tool calls)."
    )

    return Agent(
        name="Dataset Explorer",
        role="Data analyst using CrewAI",
        goal=(
            "Inspect datasets, call the dataset_preview tool once to gather a sample, "
            "and then provide a concise summary without looping."
        ),
        backstory=(
            "An expert analyst who quickly understands tabular data and "
            "provides concise summaries."
        ),
        tools=TOOLS,
        llm=llm,
        verbose=True,
        max_iter=3,
        max_retry_limit=1,
        allow_delegation=False,
        system_template=system_template,
        prompt_template=prompt_template,
    )


AGENTS = [create_data_agent]

