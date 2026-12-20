"""Local PDF outline index and bounded text retrieval. Page numbers start at 1."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]


def fingerprint(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(chunk)
    return digest.hexdigest()


def outline(reader, items, depth=0):
    for item in items:
        if isinstance(item, list):
            yield from outline(reader, item, depth + 1)
        else:
            page = reader.get_destination_page_number(item)
            if page is not None and 0 <= page < len(reader.pages):
                yield {'page': page + 1, 'depth': depth, 'title': ' '.join(item.title.split())}


def select_pages(spec, count, limit):
    match = re.fullmatch(r'(\d+)(?:-(\d+))?', spec)
    if not match:
        raise ValueError('Укажи страницу или диапазон, например 8-10.')
    first = int(match[1])
    last = int(match[2] or first)
    if not 1 <= first <= last <= count or last - first + 1 > limit:
        raise ValueError(f'Допустимы страницы 1–{count}, максимум {limit} за запрос.')
    return range(first, last + 1)


def extract(reader, pages, query=None):
    hits = []
    for page in pages:
        text = reader.pages[page - 1].extract_text() or ''
        if not text.strip():
            print(f'PDF {page}: нет текста, проверь изображение или OCR.', file=sys.stderr)
        elif query is None:
            print(f'--- PDF {page} ---\n{text}')
        elif query.casefold() in ' '.join(text.split()).casefold():
            hits.append(page)
    if query is not None:
        print('PDF:', ', '.join(map(str, hits)) or 'совпадений нет')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['index', 'find', 'read'])
    parser.add_argument('course', help='идентификатор курса, например frm')
    parser.add_argument('value', help='путь к PDF для index, диапазон страниц для find/read')
    parser.add_argument('--query')
    parser.add_argument('--toc', type=Path, help='JSON с проверенными заголовками и номерами PDF')
    parser.add_argument('--replace', action='store_true')
    args = parser.parse_args()
    if not re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9_-]*', args.course):
        parser.error('Недопустимый идентификатор курса.')
    target = ROOT / 'courses' / args.course / 'book.json'
    if args.action == 'index':
        path = Path(args.value).expanduser().resolve(strict=True)
        digest = fingerprint(path)
        if target.exists() and not args.replace:
            old = json.loads(target.read_text(encoding='utf-8'))
            if old['sha256'] != digest or args.toc:
                parser.error('Индекс уже существует. Выбери другой курс или явно задай --replace.')
            if old['file'] == str(path):
                print('Индекс актуален:', target)
                return
            parser.error('Путь изменился. Для обновления используй --replace.')
        reader = PdfReader(path)
        count = len(reader.pages)
        entries = list(outline(reader, reader.outline)) if not args.toc else json.loads(
            args.toc.read_text(encoding='utf-8'))
        if not entries:
            entries = [dict(page=n, depth=0, title=f'PDF {n}–{min(n+9,count)}')
                       for n in range(1, count + 1, 10)]
            mode = 'page-blocks'
        else:
            mode = 'manual' if args.toc else 'bookmarks'
        for entry in entries:
            if (type(entry.get('page')) is not int or not 1 <= entry['page'] <= count
                    or not isinstance(entry.get('title'), str) or not entry['title'].strip()):
                parser.error('Проверь поля page и title в оглавлении.')
        book = dict(file=str(path), sha256=digest, pages=count, mode=mode, sections=entries)
        target.parent.mkdir(parents=True, exist_ok=True)
        temp = target.with_suffix('.tmp')
        temp.write_text(json.dumps(book, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
        temp.replace(target)
        print(f'{target} · {count} стр. · {mode} · {len(entries)} записей')
        return
    book = json.loads(target.read_text(encoding='utf-8'))
    path = Path(book['file'])
    if fingerprint(path) != book['sha256']:
        parser.error('PDF изменился. Обнови индекс и проверь ссылки на страницы.')
    search = args.action == 'find'
    if search and not (args.query or '').strip():
        parser.error('Для find нужен --query.')
    pages = select_pages(args.value, book['pages'], 40 if search else 4)
    extract(PdfReader(path), pages, args.query if search else None)


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError) as error:
        sys.exit(str(error))
