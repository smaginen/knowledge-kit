# Knowledge Kit

[Full English guide](README.md) · [Русский](README.ru.md) · [Contributing](CONTRIBUTING.md) · [MIT license](LICENSE)

Turn a topic or a textbook into a course in Codex. The tutor asks one question at a time, checks whether you can solve a new case on your own, and saves the open question for your next session.

## Try a lesson

Clone the project and open the whole folder in Codex. The sample course needs no Python installation or PDF.

```sh
git clone https://github.com/smaginen/knowledge-kit.git
cd knowledge-kit
```

Start a new chat and send this message.

```text
$kk start credit-risk — teach me in English
```

Try answering the first question. In a new chat, send `$kk continue` to resume or `$kk status` to inspect your progress. Use `$kk review` for spaced review and `$kk exam` for a practice assessment. These are chat prompts. Codex handles assessment and file updates during each turn. Nothing runs between sessions.

![Sample course map showing three learning goals](docs/course-map.en.png)

The bundled [example](examples/credit-risk/INDEX.md), templates and skill instructions are in Russian. The tutor follows your language and retains English technical terms. Open `templates/map.html` locally for the demo. Your personal map is in `student/<course-id>/map.html`. Refresh it after a lesson.

## Use your own book

For PDF support, install Python 3.9 or newer and run the following from the project root.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
mkdir -p sources
```

Place a PDF you have permission to process in `sources/book.pdf`. In Codex, send `$kk start a course called mybook using sources/book.pdf`. The [PDF helper](scripts/book.py) indexes bookmarks and retrieves selected pages. Without bookmarks it groups pages in tens. Scans require external OCR. Verify quotations, formulas and assessments against your source.

Git ignores `sources/`, `courses/` and `student/`. Selected text enters the Codex conversation. Keep books, personal progress and local paths out of public reports. See the [security policy](SECURITY.md) for private reporting.
