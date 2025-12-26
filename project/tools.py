from __future__ import annotations

"""Utility tools for data analysis agents."""

import csv
from pathlib import Path
from typing import Iterable, List

from crewai.tools.base_tool import tool


def _format_table(rows: Iterable[List[str]]) -> str:
    rows_list = [list(map(str, row)) for row in rows]
    if not rows_list:
        return "No data to display."

    column_widths = [
        max(len(row[idx]) for row in rows_list if idx < len(row))
        for idx in range(max(len(row) for row in rows_list))
    ]

    formatted_lines = []
    for row in rows_list:
        padded_cells = [
            row[idx].ljust(column_widths[idx]) if idx < len(row) else "".ljust(column_widths[idx])
            for idx in range(len(column_widths))
        ]
        formatted_lines.append(" | ".join(padded_cells).rstrip())
    return "\n".join(formatted_lines)


@tool("dataset_preview", max_usage_count=1)
def dataset_preview(path: str, limit: int = 5) -> str:
    """Return a simple preview of the first few rows in a CSV file."""
    file_path = Path(path).expanduser().resolve()
    if not file_path.exists():
        return f"Dataset not found at {file_path}"

    rows: List[List[str]] = []
    try:
        with file_path.open("r", encoding="utf-8", newline="") as csv_file:
            reader = csv.reader(csv_file)
            header = next(reader, None)
            if header:
                rows.append(header)

            for index, row in enumerate(reader, start=1):
                rows.append(row)
                if index >= limit:
                    break
    except Exception as error:  # pragma: no cover - defensive
        return f"Failed to read CSV: {error}"

    if not rows:
        return "Dataset is empty."

    return _format_table(rows)


TOOLS = [dataset_preview]

