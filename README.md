# RepoPulse — Live GitHub Star & README Conversion Auditor

[![CI](https://github.com/Reda-Yh/repopulse/actions/workflows/ci.yml/badge.svg)](https://github.com/Reda-Yh/repopulse/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)

> CLI & Python library that audits any GitHub repo's README, issues, and setup friction in 5 seconds and outputs an actionable conversion score.

## Live Terminal Demo

```bash
$ repopulse scan .
{
  "target": ".",
  "risk_score": 0,
  "security_grade": "A",
  "findings": []
}
```

## Problem Solved

Open source maintainers lose 70%+ of repo visitors because their README lacks quickstarts, benchmarks, and clear visual hooks.

## Key Features

- **Zero-config CLI entrypoint with rich terminal output**
- **One-command terminal scorecard + auto-generated conversion-optimized README diff.**
- **JSON & Markdown report export for CI/CD integration**
- **WOW Feature:** One-command terminal scorecard + auto-generated conversion-optimized README diff.
- **Zero Dependencies:** Pure Python 3.12+ standard library, fast CI execution.

## Quick Install

```bash
git clone https://github.com/Reda-Yh/repopulse.git
cd repopulse
pip install -e .
repopulse scan .
```

## Usage Example

```python
from repopulse.core import analyze_target

report = analyze_target(".")
print(report.to_dict())
```

## Architecture

```mermaid
flowchart LR
  CLI[CLI / Python API] --> Core[Analyzer Engine]
  Core --> Scorer[Metrics & Scoring]
  Scorer --> Report[Markdown / JSON Output]
```

## Comparison with Alternatives

| Capability | repopulse | Typical Legacy Scripts |
|---|---|---|
| Zero-config CLI (`repopulse scan`) | Yes | Manual config required |
| Automated CI & Pytest suite | Included | DIY |
| JSON output for CI/CD gates | Built-in | Ad-hoc |

## Roadmap

- v0.1: Core CLI + JSON/Markdown output + unit tests
- v0.2: GitHub Action integration & PR comment bot
- v0.3: Interactive web dashboard & plugin ecosystem

## Contributing

Contributions are welcome! Please open an issue or submit a pull request with passing `pytest` and `ruff` checks.

## License

MIT
