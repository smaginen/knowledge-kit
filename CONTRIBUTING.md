# Contributing to Knowledge Kit

Issues and pull requests are welcome in English or Russian. Start with a learning problem you can reproduce. A short example of where the tutor lost your place is more useful than a full transcript.

## Make a change

1. Fork the repository, clone your fork and create a topic branch.
2. Keep the change focused. Course instructions live in [.agents/skills](.agents/skills/), reusable files in [templates](templates/) and the sample in [examples/credit-risk](examples/credit-risk/). Follow the [teaching principles](CONSTITUTION.md).
3. Use a fictional case or a PDF generated in a test. Keep source books, local paths, private courses, credentials and student records out of the diff.
4. Run the checks below. Describe the behavior you verified and any limitations in your pull request.

## Check the PDF helper

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m unittest discover -s tests -v
git diff --check
git diff --cached --check
```

## Check a teaching change

In a fresh clone, run `$kk start credit-risk` in Codex. Check that the tutor asks one diagnostic question and withholds the answer. Respond once and start a new chat with `$kk continue`. Confirm that the saved question resumes without scoring your answer twice. For map changes, open `templates/map.html` locally and switch topics. The score should stay unchanged.

Use only material you can contribute under the [MIT license](LICENSE). Follow the [code of conduct](CODE_OF_CONDUCT.md) and report security issues [privately](SECURITY.md).

## Continuous integration

[GitHub Actions template](docs/ci.yml.example) runs the same tests on Python 3.9 and 3.13. It is inactive until a maintainer with workflow permissions copies it to `.github/workflows/ci.yml` and pushes the file.
