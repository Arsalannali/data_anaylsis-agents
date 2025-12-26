from __future__ import annotations

"""Task definitions for the CrewAI project."""

from crewai import Task

from .agents import create_data_agent


def create_dataset_preview_task(dataset_path: str) -> Task:
    """Generate a task that asks the agent to preview a dataset."""
    agent = create_data_agent()
    description = (
        "Preview the dataset located at {path}. Call the dataset_preview tool once, "
        "capture the returned rows, and immediately summarize notable patterns without re-running the tool."
    ).format(path=dataset_path)

    expected_output = (
        "A concise summary containing:\n"
        "- A table preview of the dataset\n"
        "- Notable observations about the data\n"
        "- Suggestions for next analytical steps"
    )

    return Task(
        name="Dataset Preview Task",
        description=description,
        agent=agent,
        expected_output=expected_output,
        async_execution=False,
        human_input=False,
    )


TASKS = [create_dataset_preview_task]

