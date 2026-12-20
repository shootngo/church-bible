#!/usr/bin/env python3
"""Unit tests for tools/fetch_sermon.py: download retries and sermon-notes outline parsing.

Run from the repo root:  python -m unittest discover -s tools -p "test_*.py" -v
Only the standard library is needed (the parsing tests use text as pypdf extracts it).
"""
import io
import os
import sys
import unittest
import urllib.error
from email.message import Message
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fetch_sermon as fs  # noqa: E402

URL = "https://broadwaychurch.org/s/UPDATED-2026-12-20-Sermon-Notes-Blank-Updated.pdf"

# Text exactly as pypdf 5.1.0 extract_text() returns it for the two Broadway PDFs.
TEXT_2026_12_20 = (
    "Are  You  In  A  Christmas  Frame  of  Mind?   Philippians  2:5-11  (pg.  921)  Four  Reasons  Why  Jesus  is  an  "
    "Indescribable  Gift:   1.  He\u2019s  ______________________  (v.  6)  _______________________________________________________\n"
    "_______________________________________________________\n"
    "_______________________________________________________\n"
    "  2.  He\u2019s  a  __________________  (v.  7)  _______________________________________________________\n"
    "_______________________________________________________\n"
    "_______________________________________________________\n"
    "  3.  He  ____________________  (v.  8)  _______________________________________________________\n"
    "_______________________________________________________\n"
    "_______________________________________________________\n"
    "  4.  He\u2019s  ____________________  (vv.  9-11).   _______________________________________________________\n"
    "_______________________________________________________\n"
    "_______________________________________________________\n"
    " \n"
    "Dr.  Mark  Livingston,  Lead  Pastor  |  Broadway  Baptist  Church  \n"
    "December\n \n20,\n \n2026\n "
)
TEXT_2026_12_13 = (
    "The  Work  is  Never  Finished   Nehemiah  13:1-31  (pg.  380)  What  A  Winning  Spiritual  Attitude  Looks  Like:   "
    "1.  Keep  _____________________  _______________________________________________________\n"
    "_______________________________________________________\n"
    "_______________________________________________________\n"
    "_______________________________________________________\n"
    "  2.  Keep  _______________________   _______________________________________________________\n"
    "_______________________________________________________\n"
    "_______________________________________________________\n"
    "_______________________________________________________\n"
    "  3.  Keep  ____________________   _______________________________________________________\n"
    "_______________________________________________________\n"
    "_______________________________________________________\n"
    "_______________________________________________________\n"
    " \n"
    "Dr.  Mark  Livingston,  Lead  Pastor  |  Broadway  Baptist  Church  \n"
    "Nehemiah:\n \nRevive\n \nUs\n \nAgain\n \n|\n  \nDecember\n \n13,\n \n2026\n "
)


def http_error(code, retry_after=None):
    hdrs = Message()
    if retry_after is not None:
        hdrs["Retry-After"] = str(retry_after)
    return urllib.error.HTTPError(URL, code, "err", hdrs, io.BytesIO(b""))


class FakeResponse:
    def __init__(self, data):
        self.data = data

    def read(self):
        return self.data

    def geturl(self):
        return URL

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


class RetryTests(unittest.TestCase):
    def run_get(self, outcomes, **kw):
        calls, sleeps = [], []
        seq = list(outcomes)

        def fake_urlopen(req, timeout=None):
            calls.append(req.full_url)
            item = seq.pop(0)
            if isinstance(item, Exception):
                raise item
            return FakeResponse(item)

        with mock.patch.object(fs.urllib.request, "urlopen", fake_urlopen):
            try:
                result = fs.get(URL, sleep=sleeps.append, **kw)
                err = None
            except Exception as e:  # noqa: BLE001
                result, err = None, e
        return result, err, calls, sleeps

    def test_success_first_try_no_sleep(self):
        result, err, calls, sleeps = self.run_get([b"%PDF"])
        self.assertIsNone(err)
        self.assertEqual(result, (b"%PDF", URL))
        self.assertEqual(len(calls), 1)
        self.assertEqual(sleeps, [])

    def test_503_then_success(self):
        result, err, calls, sleeps = self.run_get([http_error(503), b"ok"])
        self.assertIsNone(err)
        self.assertEqual(result[0], b"ok")
        self.assertEqual(len(calls), 2)
        self.assertEqual(sleeps, [fs.BACKOFF])

    def test_repeated_503_backs_off_exponentially_then_raises(self):
        result, err, calls, sleeps = self.run_get([http_error(503) for _ in range(fs.RETRIES)])
        self.assertIsInstance(err, urllib.error.HTTPError)
        self.assertEqual(err.code, 503)
        self.assertEqual(len(calls), fs.RETRIES)
        self.assertEqual(sleeps, [fs.BACKOFF * 2 ** i for i in range(fs.RETRIES - 1)])

    def test_429_and_other_5xx_are_retried(self):
        for code in (429, 500, 502, 504):
            with self.subTest(code=code):
                result, err, calls, sleeps = self.run_get([http_error(code), b"ok"])
                self.assertIsNone(err)
                self.assertEqual(len(calls), 2)

    def test_404_is_not_retried(self):
        result, err, calls, sleeps = self.run_get([http_error(404), b"ok"])
        self.assertIsInstance(err, urllib.error.HTTPError)
        self.assertEqual(err.code, 404)
        self.assertEqual(len(calls), 1)
        self.assertEqual(sleeps, [])

    def test_network_and_timeout_errors_are_retried(self):
        for e in (urllib.error.URLError("dns failure"), TimeoutError("timed out"), ConnectionResetError("reset")):
            with self.subTest(err=type(e).__name__):
                result, err, calls, sleeps = self.run_get([e, b"ok"])
                self.assertIsNone(err)
                self.assertEqual(result[0], b"ok")
                self.assertEqual(len(calls), 2)

    def test_retry_after_header_is_honored(self):
        result, err, calls, sleeps = self.run_get([http_error(429, retry_after=20), b"ok"])
        self.assertIsNone(err)
        self.assertEqual(sleeps, [20])

    def test_retry_after_is_capped(self):
        result, err, calls, sleeps = self.run_get([http_error(503, retry_after=3600), b"ok"])
        self.assertIsNone(err)
        self.assertEqual(sleeps, [fs.MAX_WAIT])


class ParseTests(unittest.TestCase):
    def test_dec_20_outline(self):
        out = fs.parse(TEXT_2026_12_20, "Philippians 2:5-11")
        self.assertEqual(out["title"], "Are You In A Christmas Frame of Mind?")
        self.assertEqual(out["passage"], "Philippians 2:5-11")
        self.assertEqual(out["preacher"], "Dr. Mark Livingston")
        self.assertEqual(out["series"], "")
        self.assertEqual(out["heading"], "Four Reasons Why Jesus is an Indescribable Gift")
        self.assertEqual(out["points"], ["He\u2019s ____ (v. 6)", "He\u2019s a ____ (v. 7)", "He ____ (v. 8)", "He\u2019s ____ (vv. 9-11)."])

    def test_dec_13_outline_matches_original_clean_entry(self):
        out = fs.parse(TEXT_2026_12_13, "")
        self.assertEqual(out, {
            "title": "The Work is Never Finished",
            "preacher": "Dr. Mark Livingston",
            "passage": "Nehemiah 13:1-31",
            "series": "Nehemiah: Revive Us Again",
            "heading": "What A Winning Spiritual Attitude Looks Like",
            "points": ["Keep ____", "Keep ____", "Keep ____"],
        })

    def test_no_field_keeps_underscores_or_swallows_other_fields(self):
        for text in (TEXT_2026_12_20, TEXT_2026_12_13):
            out = fs.parse(text)
            self.assertNotIn("_", out["title"])
            self.assertNotIn("_", out["heading"])
            self.assertNotIn(out["passage"], out["title"])
            self.assertNotRegex(out["title"], r"\b1\.")
            for p in out["points"]:
                self.assertFalse(p.endswith("_ ____"), p)
                self.assertNotRegex(p, r"_{5,}")

    def test_point_one_is_kept_when_lines_are_separate(self):
        text = ("Grace Upon Grace\nJohn 1:14-18 (pg. 843)\nThree Gifts:\n"
                "1. Truth ____\n________\n2. Grace ____\n________\n"
                "Dr. Brady Hanssen, Lead Pastor | Broadway Baptist Church\n")
        out = fs.parse(text)
        self.assertEqual(out["title"], "Grace Upon Grace")
        self.assertEqual(out["heading"], "Three Gifts")
        self.assertEqual(out["points"], ["Truth ____", "Grace ____"])
        self.assertEqual(out["preacher"], "Dr. Brady Hanssen")

    def test_passage_from_page_when_pdf_has_none(self):
        out = fs.parse("Some Title\n1. First ____\n2. Second ____\n", "Romans 8:28")
        self.assertEqual(out["passage"], "Romans 8:28")
        self.assertEqual(out["points"], ["First ____", "Second ____"])


if __name__ == "__main__":
    unittest.main()
