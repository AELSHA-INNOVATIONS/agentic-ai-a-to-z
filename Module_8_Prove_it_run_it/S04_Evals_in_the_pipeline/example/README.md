# Two pipeline files to read

These two files are examples. GitHub only starts workflows that lie in `.github/workflows` at the top of a repository, so
nothing here runs by itself. They belong to a larger layout (`evals/run.py`, `tests/`, `requirements.txt`) than this folder has.

- `.github/workflows/evals.yml`: its form was checked with actionlint 1.7.12. Its `run:` commands were tried on our own
  computer, against the larger layout. It was never run at GitHub. Login, vault and saved results were left out.
- `cloudbuild.yaml`: only its form was checked. It was never run at Google Cloud.

`LOGIN` and `VAULT_READER` are names of settings, not secrets. No key stands in either file.

---

<sub>© 2026 Aelsha Innovations · [Agentic AI Engineering from A to Z](../../../README.md)</sub>
