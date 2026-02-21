# Contributing Guide

Thanks for contributing to `openclaw-skill-safety-kit`.

## Development setup

```bash
git clone https://github.com/<you>/openclaw-skill-safety-kit.git
cd openclaw-skill-safety-kit
python3 --version
```

No third-party dependencies are required for the minimal linter.

## Run tests

```bash
python3 -m unittest discover -s linter/tests -p 'test_*.py' -v
```

## Run linter locally

```bash
python3 -m linter.main lint linter/testdata/good
python3 -m linter.main lint linter/testdata/bad
```

## Commit convention

Use Conventional Commits where possible:
- `feat:` new rule/capability
- `fix:` bug fix
- `docs:` documentation only
- `test:` tests only
- `chore:` maintenance

## Pull Request checklist

- [ ] Added/updated tests
- [ ] Ran unit tests locally
- [ ] Updated docs when behavior changed
- [ ] Kept wording realistic ("reduces risk", not "guarantees safety")
