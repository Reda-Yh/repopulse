"""Tests for README conversion auditor."""

from pathlib import Path

from repopulse.core import analyze_target


def test_scores_high_converting_readme(tmp_path: Path) -> None:
    (tmp_path / "README.md").write_text(
        "# Tool\n## Demo\n![demo](demo.gif)\n## Install\n`pip install x`\n```python\nprint(1)\n```\n## Architecture",
        encoding="utf-8",
    )
    (tmp_path / "LICENSE").write_text("MIT", encoding="utf-8")
    report = analyze_target(tmp_path)
    assert report.conversion_score == 100
