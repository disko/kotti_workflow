# kotti_workflow

[![CI](https://github.com/disko/kotti_workflow/actions/workflows/ci.yml/badge.svg)](https://github.com/disko/kotti_workflow/actions/workflows/ci.yml)

`kotti_workflow` is a workflow integration add-on for the [Kotti CMS](https://github.com/Kotti/Kotti). It wraps `repoze.workflow` to provide content state management (e.g. private → public transitions) for Kotti content objects, configured via ZCML and exposed through Kotti's editing UI.

## Installation

```bash
uv add kotti_workflow
```

Then add `kotti_workflow.includeme` to your `kotti.configurators` setting in your Pyramid `.ini` file.

## Development

```bash
uv sync --group test
uv run pytest
uv run ruff check .
```
