# Knowledge Kit

[Русский](README.ru.md) · [Sample course](examples/credit-risk/INDEX.md) · [Contributing](CONTRIBUTING.md) · [MIT license](LICENSE)

Knowledge Kit turns a topic or textbook into a course you can work through in Codex. The tutor asks one question at a time, gives you a new problem to solve independently, and saves the open question so you can pick up where you left off.

## Try your first lesson

Clone the repository and open the `knowledge-kit` folder in Codex. The sample lesson requires no PDF, Python installation, or server.

```sh
git clone https://github.com/smaginen/knowledge-kit.git
cd knowledge-kit
```

Start a new chat and send this message.

```text
$kk start credit-risk — teach me in English
```

The [sample course](examples/credit-risk/INDEX.md) starts with a practical question. If a bank received enough collateral yesterday, why might it still lose money when a counterparty defaults today? Answer the tutor in your own words. After a few questions, it will suggest what to practice next.

On a fresh clone, `$kk start` also opens the sample. Once you have a course in progress, the same command resumes it. The bundled materials and skill instructions are in Russian. The tutor follows your language and keeps technical terms in English.

## Follow your progress

![English preview of the sample course map with Netting selected and three topics awaiting assessment](docs/course-map.en.png)

Open `templates/map.html` in a browser to explore the original Russian demo. Select a topic to see its prerequisites and how to check your understanding. Browsing the map leaves your score unchanged.

During a lesson, Codex updates your personal map in `student/<course-id>/map.html`. Refresh the page after a turn to see the latest changes.

| What you want to do | Message in Codex |
| --- | --- |
| See your progress and the next step | `$kk status` |
| Resume the open question in a new chat | `$kk continue` |
| Move to the next unfinished step | `$kk next` |
| Ask for a worked example | `$kk explain` |
| Defer a topic without a score | `$kk skip` |
| Revisit a weak topic when it is due | `$kk review` |
| Try a practice exam | `$kk exam` |

You can also use ordinary language. Codex assesses each attempt against the [teaching principles](CONSTITUTION.md). Ask it to explain the evidence behind a score if you disagree. No background process schedules lessons or checks your answers between sessions.

## Study from a PDF

Install Python 3.9 or newer. From the project root, create a virtual environment and install the PDF dependency.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
mkdir -p sources
```

Save a book you have permission to use as `sources/book.pdf`. To start a course right away, send `$kk start a course called mybook using sources/book.pdf` in Codex.

If you prefer to inspect the outline first, try these prompts one at a time. The second assumes the book covers Margin Period of Risk (MPOR).

```text
$kk-ingest Index sources/book.pdf for the frm course. Show only the outline and section map.
```

```text
$kk-ingest Find MPOR in the frm course, verify the definition against the book, and create a concept card with an example.
```

### Inspect the source yourself

The [PDF helper](scripts/book.py) extracts bookmarks and text. Codex uses that material to build the course map, explain concepts, and update cards. To check a passage yourself, substitute page numbers from your book in the commands below.

```sh
.venv/bin/python scripts/book.py index frm sources/book.pdf
.venv/bin/python scripts/book.py find frm 160-170 --query "margin period of risk"
.venv/bin/python scripts/book.py read frm 166
```

- `index` records the absolute path, SHA-256 checksum, page count, and outline in `courses/frm/book.json`. Checksum verification reads the entire file as bytes. If the file moves, repeat `index` with its new path and `--replace`. Recheck card references when changing editions.
- `find` searches up to 40 pages at a time and returns matching page numbers. `read` extracts text from up to four pages. Both use physical PDF pages starting at 1. Scanned pages require external OCR.
- Without bookmarks, the helper groups pages in tens. To supply a verified outline, save a JSON array like the one below in `courses/frm/toc.json` and repeat `index` with `--toc courses/frm/toc.json --replace`.

```json
[{"page": 8, "depth": 0, "title": "Chapter 1"}, {"page": 12, "depth": 1, "title": "Example"}]
```

## Work with individual skills

The [main skill](.agents/skills/kk/SKILL.md) calls six supporting skills as needed. You can also use them directly for a single task.

| Skill | Example prompt |
| --- | --- |
| [Index a book](.agents/skills/kk-ingest/SKILL.md) | `$kk-ingest Check where chapter 12 starts in the frm PDF.` |
| [Map a course](.agents/skills/kk-map/SKILL.md) | `$kk-map Map chapters 12–21 of the frm course and identify prerequisites.` |
| [Create a concept card](.agents/skills/kk-card/SKILL.md) | `$kk-card Explain MPOR in the frm course and link it to collateral.` |
| [Build a practice case](.agents/skills/kk-case/SKILL.md) | `$kk-case Create a case where a counterparty defaults between margin calls.` |
| [Resume a lesson](.agents/skills/kk-tutor/SKILL.md) | `$kk-tutor Resume the frm course at my last question.` |
| [Review a topic](.agents/skills/kk-review/SKILL.md) | `$kk-review Check my weakest overdue topic in the frm course.` |

Keep the whole repository together. The skills rely on the [templates](templates/) and [project instructions](AGENTS.md). If the skills are missing, open the repository root containing `.agents/skills/` and start a new chat.

## Data and privacy

Your course materials live in `courses/`. Codex saves the open question in `student/<course-id>/state.md` and scores and review dates in `student/<course-id>/progress.md`. To continue on another machine, transfer your local course and student folders separately and reconnect any source PDFs.

Git ignores `courses/`, `student/`, `sources/`, PDF and EPUB files, and `.env*` by default. Selected passages enter the Codex conversation. Use only material you have permission to process this way. Keep books, personal maps, local paths, and lesson histories out of public issues and pull requests.

## Contributing

See the [contribution guide](CONTRIBUTING.md) for a sample lesson check and the [code of conduct](CODE_OF_CONDUCT.md) for community expectations. With the PDF dependencies installed, run the tests from the project root.

```sh
.venv/bin/python -m unittest discover -s tests -v
```

[Report a bug or suggest a feature](https://github.com/smaginen/knowledge-kit/issues/new/choose). For security issues, follow the [private reporting instructions](SECURITY.md).

## License

The [MIT license](LICENSE) covers the contents of this repository. Books you supply retain their original licenses.
