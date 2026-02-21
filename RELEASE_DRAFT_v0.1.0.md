# v0.1.0 — Initial Public Draft (Release Draft)

## Summary

`openclaw-skill-safety-kit` v0.1.0 is the first public baseline release.

This release introduces:
- security-first templates,
- a minimal runnable linter,
- test fixtures (`good/bad/edge`),
- CI workflow for lint + unit tests,
- docs for threat model and best practices,
- a practical example skill (`safe-xhs-publisher`).

> Positioning: best-effort guardrails to **reduce risk**, not a guarantee of security.

---

## Highlights

### 1) Templates with safer defaults
- `templates/SKILL.md.safe.template`
- `templates/policy.yaml`

### 2) Minimal linter (`python3 -m linter.main lint <dir>`)
Rules included:
- detect shell/exec requests
- detect social-engineering phrases (e.g., copy/paste command style)
- detect broad domain allowlists (`*`, `all`, etc.)
- detect suspicious paths outside workspace constraints

### 3) Tests + CI
- Unit tests under `linter/tests/`
- GitHub Actions CI on push/PR

### 4) Docs + Example
- `docs/threat-model.md`
- `docs/best-practices.md`
- `examples/safe-xhs-publisher/`

---

## Known limitations (v0.1.0)

- Rule set is intentionally small and heuristic-based.
- Some false positives/negatives are expected.
- No secret scanning yet.
- No policy schema validation yet.

---

## Upgrade / Adoption

```bash
python3 -m linter.main lint examples/safe-xhs-publisher
python3 -m unittest discover -s linter/tests -p 'test_*.py' -v
```

---

## Next roadmap (candidate)

- configurable severity profiles (strict/standard)
- policy schema + richer parser
- baseline suppression file
- pre-commit integration
- changelog automation for releases
