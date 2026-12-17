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


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read(), r.geturl()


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


def parse(text, page_passage=""):
    lines = [re.sub(r"[ \t]+", " ", l).strip() for l in re.split(r"\n|\s\|\s", text)]
    lines = [l for l in lines if l]
    out = {"title": "", "preacher": "", "passage": "", "series": "", "heading": "", "points": []}
    # passage
    for i, l in enumerate(lines):
        m = REF_RX.search(l)
        if m and len(l) < 90:
            out["passage"] = re.sub(r"\s*\(.*?\)\s*$", "", m.group(0)).strip()
            before = l[:m.start()].strip(" -:\u2013")
            if before and len(before) > 3:
                out["title"] = before.title() if before.isupper() else before
            elif i > 0 and not out["title"]:
                out["title"] = lines[i - 1]
            break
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
        m = re.search(r"((?:Dr\.|Rev\.|Pastor)\s+)?([A-Z][a-z]+ [A-Z][a-z]+),?\s+(?:Lead |Senior |Associate |Executive |Connections |Teaching )?Pastor", text)
        if m:
            out["preacher"] = ((m.group(1) or "") + m.group(2)).strip()
    # series: a line like "Nehemiah: Revive Us Again" that is not the passage
    for l in lines:
        if ":" in l and not REF_RX.search(l) and len(l) < 70 and not re.match(r"^\d", l):
            a, b = l.split(":", 1)
            if 1 <= len(a.split()) <= 4 and b.strip() and "pastor" not in l.lower() and "http" not in l.lower():
                out["series"] = l.strip()
                break
    # outline
    first_point = None
    for i, l in enumerate(lines):
        m = re.match(r"^(\d{1,2})[.)]\s*([A-Za-z_].*)$", l)
        if m and not REF_RX.match(l):
            p = re.sub(r"_{2,}", "____", m.group(2)).strip()
            if "____" not in p and len(p.split()) <= 3:
                p += " ____"
            out["points"].append(p)
            if first_point is None:
                first_point = i
    if first_point:
        cand = lines[first_point - 1]
        if cand not in (out["title"],) and not REF_RX.search(cand):
            out["heading"] = cand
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
    pdf = find_pdf(raw, base)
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
