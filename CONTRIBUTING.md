# Contributing to Telcora

This is a paced educational project. Read `AGENTS.md`, `ROADMAP.md`, and the requested
entry in `docs/roadmap.md` before proposing changes. Do not implement future days
without an explicit request. Discuss larger changes in an
issue after repository publication; prefer one focused pull request per learning
outcome. Public contribution links are not advertised before the repository exists.

## Local workflow

1. Use Python 3.12 and stable Rust. After the initial lockfile is verified, run
   `make install`; this creates the environment and installs local pre-commit hooks.
2. Create a descriptive branch, such as `docs/day-002-python-values`.
3. Explain the concept and design, implement the smallest useful behavior, and add
   tests for new functions and regressions. Use synthetic data fixtures.
4. Run `make format`, `make api-format`, `make check`, and
   `uv run --locked pre-commit run --all-files` before committing.
5. Tick verified items in the [daily checklist](docs/roadmap.md) and update
   relevant technical documentation. Mark the day complete only after verifying
   all its tasks and acceptance criteria.
6. Review `git diff`, staged files, data/secret exclusions, and the current Git remote.
7. Commit meaningful work; do not create empty commits or manipulate commit dates.
   Push only with the user's authorization when acting as an assistant.

## Style and commits

Repository code, comments, documents, and commit messages are English. Mentoring
conversation with the author is Indonesian. Prefer clear names, small functions,
type hints where useful, idiomatic Result/Option errors, and minimal dependencies.
Do not add generalized frameworks before a concrete need.

Use Conventional Commits: `feat:`, `fix:`, `docs:`, `test:`, `refactor:`, `chore:`,
`ci:`, or `perf:` with a concise English description. For example:
`test: verify backend startup behavior`. Do not split one small change into artificial
commits. Never force push or discard another contributor's work.

## Reviews and reporting

Include motivation, current behavior, intended behavior, tests actually run,
limitations, and relevant learning-day context. Do not invent results, screenshots,
accuracy, or performance. Report bugs with synthetic reproduction steps and redact
personal data. Feature proposals must identify whether they belong in the current
MVP or the post-Day-100 backlog. Follow `CODE_OF_CONDUCT.md` and `SECURITY.md`.

## Licensing

Contribute original code you have the right to license under MIT. Preserve third-party
notices. Dataset/model artifacts require separate provenance and rights review;
never assume the repository license covers them. No contributor agreement or
organizational affiliation is implied.
