# cv-data-extractor

[![CI](https://github.com/Nii-Armah/cv-data-extractor/actions/workflows/ci.yml/badge.svg)](https://github.com/Nii-Armah/cv-data-extractor/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.14-blue.svg)
[![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv)
[![Ruff](https://img.shields.io/badge/code%20style-ruff-000000.svg)](https://github.com/astral-sh/ruff)
[![Checked with ty](https://img.shields.io/badge/checked%20with-ty-blueviolet)](https://github.com/astral-sh/ty)
[![pytest](https://img.shields.io/badge/tested%20with-pytest-0A9EDC.svg)](https://docs.pytest.org/)

An intelligent system for extracting structured data from CVs.

## Project Layout

- `src/cv_data_extractor/` — package source (`__init__.py`, `main.py`, `utils.py`, `client.py`, `types.py`)
- `tests/fixtures/` — sample CV test files
- `.github/workflows/ci.yml` — automated lint, format, type, and test checks
- `.env.example` - Environment setup template

## Development Setup

Clone the repository and install dependencies into the local environment using `uv`:

```powershell
git clone https://github.com/Nii-Armah/cv-data-extractor.git
cd cv-data-extractor
uv sync --locked --dev
```

### Running Checks

Run linting, formatting, type checking, and tests manually:

```powershell
uv run ruff check
uv run ruff format --check
uv run ty check
uv run pytest
```

### Pre-commit Hooks

Install Git hooks so checks run automatically before commits:

```powershell
uv run pre-commit install
```

To run all configured hooks across the repository on demand:

```powershell
uv run pre-commit run --all-files
```

## Roadmap & Future Improvements
- [ ] Refactor LM call interface: Evolve it 
- [ ] **Add mocked unittests for LM interface:** Validates happy and sad path handling by surrounding code (rate limits, malformed JSON etc.)
- [ ] **Add record-and-replay integration tests:** 
- [ ] **Live Evaluation Pipeline:** Add a gated smoke-test suite to validate prompt quality against the live API.