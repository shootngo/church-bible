#!/usr/bin/env python3
"""Fetch this week's sermon notes from Broadway Baptist Church's weekly worship guide.

Runs in GitHub Actions Wednesday through Sunday (Broadway usually posts the notes around Wednesday). It reads the worship guide page,
finds the "Sermon Notes" PDF, pulls the title, preacher, passage, series and
outline from it, and saves them to sermons/index.json for the Bible app.
Only the Python standard library and pypdf are needed.
"""
import datetime as dt
import html
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

GUIDE_URL = "https://broadwaychurch.org/weekly-worship-guide"
CHURCH = "Broadway Baptist Church"
PREACHERS = ["Dr. Mark Livingston", "Dr. Brady Hanssen", "Justin Smith", "Jackson Smith", "Timothy Durham"]
UA = {"User-Agent": "Mozilla/5.0 (church-bible sermon fetcher)"}
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "sermons", "index.json")

BOOKS = ("Genesis Exodus Leviticus Numbers Deuteronomy Joshua Judges Ruth Samuel Kings Chronicles Ezra Nehemiah "
         "Esther Job Psalm Psalms Proverbs Ecclesiastes Song Isaiah Jeremiah Lamentations Ezekiel Daniel Hosea Joel "
         "Amos Obadiah Jonah Micah Nahum Habakkuk Zephaniah Haggai Zechariah Malachi Matthew Mark Luke John Acts "
         "Romans Corinthians Galatians Ephesians Philippians Colossians Thessalonians Timothy Titus Philemon Hebrews "
         "James Peter Jude Revelation").split()
REF_RX = re.compile(r"\b((?:[1-3]\s?)?(?:%s)(?: of Solomon)?)\s+(\d{1,3})(?::(\d{1,3})(?:\s*[-–]\s*(\d{1,3}(?::\d{1,3})?))?)?" % "|".join(BOOKS))


RETRY_STATUSES = {408, 425, 429, 500, 502, 503, 504}
RETRIES = 4          # total attempts
BACKOFF = 3          # seconds before the first retry; doubles each time (3, 6, 12)
MAX_WAIT = 60        # never sleep longer than this between attempts


def _retry_after(err):
    """Seconds asked for by a Retry-After header, if it is a plain number."""
    try:
        v = (err.headers or {}).get("Retry-After")
        return min(float(v), MAX_WAIT) if v is not None else None
    except Exception:
        return None


def get(url, retries=RETRIES, backoff=BACKOFF, sleep=time.sleep):
    """Download url, retrying transient failures (HTTP 408/425/429/5xx, network and timeout errors)
    with exponential backoff. Other HTTP errors (e.g. 404) are raised at once."""
    last = None
    for attempt in range(retries):
        wait = backoff * (2 ** attempt)
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read(), r.geturl()
        except urllib.error.HTTPError as e:  # subclass of URLError, so check it first
            if e.code not in RETRY_STATUSES and e.code < 500:
                raise
            last = e
            ra = _retry_after(e)
            if ra is not None:
                wait = max(wait, ra)
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            last = e
        if attempt < retries - 1:
            print("Fetch of %s failed (%s); retrying in %gs" % (url, last, min(wait, MAX_WAIT)), file=sys.stderr)
            sleep(min(wait, MAX_WAIT))
    raise last


def page_text(raw_html):
    t = re.sub(r"(?is)<(script|style).*?</\1>", " ", raw_html)
    t = re.sub(r"(?i)<br\s*/?>|</(p|h\d|li|div)>", "\n", t)
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    return "\n".join(l.strip() for l in t.splitlines() if l.strip())


def find_pdf(raw_html, base):
    links = re.findall(r'href="([^"]+)"[^>]*>(.*?)</a>', raw_html, re.I | re.S)
    best = None
    for href, label in links:
        label = re.sub(r"<[^>]+>", "", label)
        h = href.lower()
        if "sermon" in h and "note" in h:
            return urllib.parse.urljoin(base, html.unescape(href))
        if "sermon notes" in label.lower() and best is None:
            best = urllib.parse.urljoin(base, html.unescape(href))
    return best


def date_from(url):
    m = re.search(r"(20\d\d)[-_](\d\d)[-_](\d\d)", urllib.parse.unquote(url or ""))
    if m:
        return "%s-%s-%s" % m.groups()
    today = dt.date.today()
    if today.weekday() in (2, 3, 4, 5):  # Wednesday to Saturday: notes are for the coming Sunday
        return (today + dt.timedelta(days=6 - today.weekday())).isoformat()
    return (today - dt.timedelta(days=(today.weekday() + 1) % 7)).isoformat()  # Sunday to Tuesday: the latest Sunday


def pdf_text(data):
    from pypdf import PdfReader
    r = PdfReader(io.BytesIO(data))
    return "\n".join((p.extract_text() or "") for p in r.pages)


BLANK_RX = re.compile(r"_{2,}")
LONG_BLANK_RX = re.compile(r"_{30,}")  # full-width writing lines under each point
POINT_RX = re.compile(r"(?:^|\s)(\d{1,2})[.)]\s+(?=[A-Za-z_])")
FOOTER_RX = re.compile(r"\s(?:%s)\b|\s(?:(?:Dr\.|Rev\.|Pastor)\s+)?[A-Z][a-z]+ [A-Z][a-z]+,?\s+(?:Lead |Senior |Associate |Executive |Connections |Teaching )?Pastor\b|\s%s\b"
                       % ("|".join(re.escape(p) for p in PREACHERS), re.escape(CHURCH)))
MONTHS = "January February March April May June July August September October November December".split()
DATE_RX = re.compile(r"\b(?:%s)\.?\s+\d{1,2},?\s+20\d\d\b" % "|".join(MONTHS))


def _clean(s):
    """Drop the long writing lines (long runs of underscores) and turn the short fill-in blanks into '____'."""
    s = LONG_BLANK_RX.sub(" ", s)
    s = BLANK_RX.sub("____", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"(?:\s*_+)+$", "", s).strip()  # a lone leftover underscore
    return s


def _outline_points(body):
    """Find numbered outline points '1.' '2.' ... in order, even when they share a line with other text."""
    marks, want = [], 1
    for m in POINT_RX.finditer(body):
        if int(m.group(1)) == want:
            marks.append(m)
            want += 1
    pts = []
    for i, m in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(body)
        p = _clean(body[m.end():end])
        if p:
            if "____" not in p and len(p.split()) <= 3:
                p += " ____"
            pts.append(p)
    return marks, pts


def parse(text, page_passage=""):
    lines = [re.sub(r"[ \t]+", " ", l).strip() for l in re.split(r"\n|\s\|\s", text)]
    lines = [l for l in lines if l]
    # The PDF text often runs the title, passage, heading and point 1 together on one line,
    # so parse the outline from the whole text as one stream of words.
    flat = re.sub(r"\s+", " ", text.replace("\u00a0", " ")).strip()
    out = {"title": "", "preacher": "", "passage": "", "series": "", "heading": "", "points": []}
    # passage
    ref_end = None
    m = REF_RX.search(flat)
    if m:
        out["passage"] = re.sub(r"\s*\(.*?\)\s*$", "", m.group(0)).strip()
        ref_end = m.end()
        before = flat[:m.start()].strip(" -:\u2013")
        if before:
            out["title"] = before.title() if before.isupper() else before
    if not out["passage"] and page_passage:
        out["passage"] = page_passage
    if not out["title"] and lines:
        out["title"] = lines[0]
    # preacher
    low = text.lower()
    for p in PREACHERS:
        last = p.split()[-1].lower()
        first = p.replace("Dr. ", "").split()[0].lower()
        if first in low and last in low:
            out["preacher"] = p
            break
    if not out["preacher"]:
        m = re.search(r"((?:Dr\.|Rev\.|Pastor)\s+)?([A-Z][a-z]+ [A-Z][a-z]+),?\s+(?:Lead |Senior |Associate |Executive |Connections |Teaching )?Pastor", flat)
        if m:
            out["preacher"] = ((m.group(1) or "") + m.group(2)).strip()
    # outline: everything after the passage (and its page note) up to the preacher/church footer
    body = flat[ref_end:] if ref_end is not None else flat
    body = re.sub(r"^\s*\(\s*(?:pg\.?|p\.?|page)\s*\d+\s*\)", "", body, flags=re.I)
    fm = FOOTER_RX.search(body)
    footer = body[fm.start():] if fm else ""
    if fm:
        body = body[:fm.start()]
    marks, pts = _outline_points(body)
    if pts:
        out["points"] = pts
        head = _clean(body[:marks[0].start()]).rstrip(":").strip()
        if head and head != out["title"] and not REF_RX.search(head):
            out["heading"] = head
    else:
        # no numbered outline found: fall back to the older line-based guess
        for i, l in enumerate(lines):
            if i > 0 and l not in (out["title"],) and not REF_RX.search(l) and not BLANK_RX.fullmatch(l):
                out["heading"] = l
                break
    # series: a line like "Nehemiah: Revive Us Again" in the footer, before the date
    tail = footer
    dm = DATE_RX.search(tail)
    if dm:
        tail = tail[:dm.start()]
    tail = tail.replace("|", " ")
    tail = re.sub(r"\s+", " ", tail).strip()
    sm = re.search(r"(?:^|Church\s|Pastor\s)((?:[1-3]\s)?[A-Z][\w' ]{0,30}?:\s*[A-Z][^:|]{1,50})$", tail)
    if sm and not REF_RX.search(sm.group(1)):
        out["series"] = sm.group(1).strip()
    if not out["series"]:
        for l in lines:
            if ":" in l and not REF_RX.search(l) and len(l) < 70 and not re.match(r"^\d", l) and l.rstrip().endswith(":") is False:
                a, b = l.split(":", 1)
                if 1 <= len(a.split()) <= 4 and b.strip() and "pastor" not in l.lower() and "http" not in l.lower() \
                        and l.strip() not in (out["heading"], out["heading"] + ":"):
                    out["series"] = l.strip()
                    break
    return out


def main():
    raw, base = get(GUIDE_URL)
    raw = raw.decode("utf-8", "ignore")
    txt = page_text(raw)
    m = re.search(r"Sunday.s Sermon\s*(.{0,200})", txt, re.S)
    page_passage = ""
    if m:
        pm = REF_RX.search(m.group(1))
        page_passage = pm.group(0) if pm else ""
    # Temporary check: show what the church page is serving to this job.
    print("PASSAGE ON PAGE:", page_passage)
    for href, label in re.findall(r'href="([^"]+)"[^>]*>(.*?)</a>', raw, re.I | re.S):
        label = " ".join(re.sub(r"<[^>]+>", " ", label).split())
        if re.search(r"sermon|note|\.pdf|/s/", href + " " + label, re.I):
            print("LINK:", repr(label[:80]), href)
    for line in txt.splitlines():
        if re.search(r"(December|January)\s+\d|Sunday.s Sermon|Sermon Notes", line):
            print("TEXT:", line[:160])
    pdf = find_pdf(raw, base)
    print("CHOSEN:", pdf)
    rec = {"date": date_from(pdf), "church": CHURCH, "pdf": pdf or "", "source": GUIDE_URL}
    if pdf:
        data, final = get(pdf)
        rec.update(parse(pdf_text(data), page_passage))
    else:
        rec.update({"title": "", "preacher": "", "passage": page_passage, "series": "", "heading": "", "points": []})
    if not (rec.get("passage") or rec.get("title")):
        print("No sermon found on the worship guide this week.")
        return 0
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    try:
        allrecs = json.load(open(OUT))
    except Exception:
        allrecs = []
    allrecs = [r for r in allrecs if r.get("date") != rec["date"]] + [rec]
    allrecs.sort(key=lambda r: r.get("date", ""), reverse=True)
    new = json.dumps(allrecs, indent=1, ensure_ascii=False)
    old = open(OUT).read() if os.path.exists(OUT) else ""
    if new != old:
        open(OUT, "w").write(new)
        print("Saved", rec["date"], rec.get("title"), "-", rec.get("preacher"))
    else:
        print("No change")
    return 0


if __name__ == "__main__":
    sys.exit(main())
