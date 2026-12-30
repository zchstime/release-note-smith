<p align="center"><img src="assets/banner.svg" alt="Release Note Smith" width="100%"></p>

# Release Note Smith

> Turn Conventional Commits into clean, categorized release notes with contributor credit.

[![CI](https://github.com/zchstime/release-note-smith/actions/workflows/ci.yml/badge.svg)](https://github.com/zchstime/release-note-smith/actions/workflows/ci.yml)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-3776AB)](pyproject.toml)
[![Zero dependencies](https://img.shields.io/badge/runtime_dependencies-0-16a34a)](pyproject.toml)
[![MIT](https://img.shields.io/badge/license-MIT-f59e0b)](LICENSE)

Release Note Smith is a focused, privacy-friendly command-line tool that solves one recurring problem without an account, API key, or opaque cloud workflow. The core is intentionally small enough to audit and useful enough to run immediately.

## Why this exists

Turn Conventional Commits into clean, categorized release notes with contributor credit. Most tools in this category either upload sensitive inputs or hide simple logic behind a subscription. This project keeps the workflow local, the output portable, and every decision explainable.

## Highlights

- Conventional Commit parsing
- Breaking-change highlighting
- Categorized Markdown output
- Scope and contributor summaries
- Works with a log file or git repository
- Python standard library only at runtime

## Quick start

```bash
git clone https://github.com/zchstime/release-note-smith.git
cd release-note-smith
python -m pip install -e .

release-notes examples/commits.txt --version 1.2.0
```

Try the safe synthetic data under [`examples/`](examples/) or run `release-notes --help` for every option.

To read a local Git repository instead of a text file:

```bash
release-notes . --repo --from-tag v1.1.0 --to-tag v1.2.0 --version 1.2.0
```

This includes commits reachable from `v1.2.0` but not from `v1.1.0` (Git's
`v1.1.0..v1.2.0` range). Omit `--to-tag` to end at `HEAD`, or omit
`--from-tag` to include the full history through the end tag. Both flags
accept local tag names, not branch names or revision expressions.
`--version` sets the heading independently of the range.

## How it works

```text
local input → deterministic analysis → evidence-rich report → portable output
```

The default path performs no network requests. Rules live in ordinary Python and reports point back to the evidence that triggered them, making the tool easy to understand, fork, and improve.

## Who it is for

- People who want a useful result in under a minute
- Developers adding a lightweight quality gate to CI
- Privacy-conscious users who prefer inspectable local tools
- Contributors looking for a compact, approachable Python project

## Test

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

CI tests Python 3.11, 3.12, and 3.13. The repository includes synthetic fixtures so contributors can reproduce behavior without private data.

## Privacy and limitations

Inputs stay on your machine in the default workflow. Generated reports can still contain excerpts from source files, so review them before sharing. Heuristics favor transparent, conservative results over pretending to be infallible.

## Roadmap

- More import and export formats
- A documented rule/plugin interface
- Optional local-model enrichment behind an explicit flag
- Community fixtures for additional real-world edge cases

Have an idea that would make this part of your daily workflow? Open a feature request. If the project saves you time, **star it so you can find it again**.

## Community

Read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting a change. By participating, you agree to [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). Security issues belong in the private process described by [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE) © 2026 zchstime
