import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch, Mock
from contextlib import redirect_stdout
from io import StringIO
from pypdf import PdfWriter
from scripts import book


class BookTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.pdf = self.root / 'book.pdf'
        self.index = self.root / 'courses/test/book.json'

    def run_cli(self, *args):
        with patch.object(book, 'ROOT', self.root), patch('sys.argv', ['book', *args]), redirect_stdout(StringIO()):
            book.main()

    def test_outline_and_repeat(self):
        writer = PdfWriter()
        writer.add_blank_page(100, 100)
        writer.add_outline_item('Chapter', 0)
        writer.write(self.pdf)
        with patch('pypdf._page.PageObject.extract_text', side_effect=AssertionError):
            self.run_cli('index', 'test', str(self.pdf))
            self.run_cli('index', 'test', str(self.pdf))
        self.assertEqual(json.loads(self.index.read_text())['sections'][0]['page'], 1)

    def test_fallback_and_manual(self):
        writer = PdfWriter()
        writer.add_blank_page(100, 100)
        writer.write(self.pdf)
        self.run_cli('index', 'test', str(self.pdf))
        self.assertEqual(json.loads(self.index.read_text())['mode'], 'page-blocks')
        toc = self.root / 'toc.json'
        toc.write_text('[{"page":1,"title":"Intro","depth":0}]')
        self.run_cli('index', 'test', str(self.pdf), '--toc', str(toc), '--replace')
        self.assertEqual(json.loads(self.index.read_text())['mode'], 'manual')

    def test_limits(self):
        for spec in ['0', '4-3', '1-5', '12', '-2']:
            with self.assertRaises(ValueError):
                book.select_pages(spec, 10, 4)

    def test_find_only_returns_numbers(self):
        reader = Mock()
        reader.pages = [Mock(), Mock(), Mock()]
        reader.pages[1].extract_text.return_value = 'Private Margin\nPeriod data'
        with redirect_stdout(StringIO()) as out:
            book.extract(reader, [2], 'margin period')
        self.assertEqual(out.getvalue().strip(), 'PDF: 2')
        reader.pages[0].extract_text.assert_not_called()
        reader.pages[2].extract_text.assert_not_called()
