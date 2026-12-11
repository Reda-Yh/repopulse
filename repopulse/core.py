"""Core README & GitHub Star Conversion Auditor."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any


@dataclass
class ConversionReport:
    """Measures how effectively a repository README converts visitors into stars."""

    target: str
    conversion_score: int
    checks: dict[str, bool]
    recommendations: list[str]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def analyze_target(target_path: str | Path) -> ConversionReport:
    """Audit a repository README and structure for star conversion readiness."""
    root = Path(target_path)
    if not root.exists():
        raise FileNotFoundError(f"Target path not found: {root}")

    readme_path = next((p for p in root.iterdir() if p.is_file() and p.name.lower().startswith("readme")), None)
    text = readme_path.read_text(encoding="utf-8", errors="ignore").lower() if readme_path else ""

    checks = {
        "has_readme": readme_path is not None,
        "has_quickstart_install": any(k in text for k in ("pip install", "uv ", "npm install", "docker")),
        "has_code_examples": "```" in text,
        "has_visual_demo": any(k in text for k in (".gif", ".png", ".svg", "demo", "asciinema")),
        "has_architecture": any(k in text for k in ("architecture", "mermaid", "diagram")),
        "has_license": (root / "LICENSE").exists(),
    }
    weights = {
        "has_readme": 20,
        "has_quickstart_install": 20,
        "has_code_examples": 20,
        "has_visual_demo": 15,
        "has_architecture": 10,
        "has_license": 15,
    }
    score = sum(weights[k] for k, ok in checks.items() if ok)
    recs = [f"Improve '{k.replace('has_', '').replace('_', ' ')}' to boost star conversion." for k, ok in checks.items() if not ok]

    return ConversionReport(
        target=str(root),
        conversion_score=score,
        checks=checks,
        recommendations=recs,
    )
