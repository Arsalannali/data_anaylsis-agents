from __future__ import annotations

"""Crew assembly and execution for the data analysis project."""

from pathlib import Path

from crewai import Crew

from .task import create_dataset_preview_task


def create_crew(dataset_path: str) -> Crew:
    """Create a Crew for previewing a dataset."""
    task = create_dataset_preview_task(dataset_path)
    return Crew(tasks=[task])


def run_preview(dataset_path: str) -> str:
    """Run the crew and return the dataset preview summary."""
    crew = create_crew(dataset_path)
    result = crew.kickoff()
    return str(result)


if __name__ == "__main__":
    default_dataset = (
        Path(__file__).resolve().parent.parent
        / "data"
        / "Mental_Health_and_Social_Media_Balance_Dataset.csv"
    )
    print(run_preview(str(default_dataset)))

