#!/usr/bin/env python3
"""Regression checks for the UniWind Insurance research package.

Run: python3 tests/verify.py
Optional: python3 tests/verify.py --offline  (skips HTTP checks; local debugging only)

Exit code 0 only when every check passes.
"""
from __future__ import annotations

import argparse
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "README.md",
    "report.md",
    "timeline.md",
    "source_ledger.md",
    "claim_verification.md",
    "x_post.md",
    "limitations.md",
    "submission.md",
    "tests/verify.py",
]

STATUSES = {"shipped", "announced", "inferred", "unverified"}
CATEGORIES = {
    "primary artifact",
    "registry fact",
    "registry/on-chain fact",
    "on-chain fact",
    "platform fact",
    "project claim",
    "third-party claim",
    "inference",
    "exclusion",
    "unverified",
    "primary artifact (verification record)",
}

PLACEHOLDERS = re.compile(r"\b(TODO|TBD|TKTK|XXX|FIXME)\b|\[insert|\[placeholder|lorem ipsum", re.I)
INVESTMENT_HYPE = re.compile(
    r"\b(guaranteed returns?|risk-free|to the moon|price target|will pump|buy now|"
    r"can't lose|sure thing)\b",
    re.I,
)
URL_RE = re.compile(r"https?://[^\s)\]<>\"'`]+")

failures: list[str] = []
passes: list[str] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    if ok:
        passes.append(name)
    else:
        failures.append(f"{name}: {detail}")


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def strip_code_and_quotes(text: str) -> str:
    text = re.sub(r"`[^`]*`", " ", text)
    text = re.sub(r"\|[^\n]*\|", " ", text)
    return text


def parse_ledger(text: str) -> dict[str, dict[str, str]]:
    entries: dict[str, dict[str, str]] = {}
    blocks = re.split(r"^#{2,3} (C\d{2})\b.*$", text, flags=re.M)
    # re.split returns [preamble, id1, body1, id2, body2, ...]
    for i in range(1, len(blocks) - 1, 2):
        cid = blocks[i]
        body = blocks[i + 1]
        fields: dict[str, str] = {}
        for key in ["Claim", "Category", "Source", "Publisher", "URL", "Publication date", "Access date", "Artifact/quote", "Confidence"]:
            m = re.search(rf"\*\*{re.escape(key)}:\*\*\s*(.+)", body)
            if m:
                fields[key] = m.group(1).strip()
        entries[cid] = fields
    return entries


def normalise_url(u: str) -> str:
    u = u.rstrip(".,;:`")
    if u.count("/") > 2 and u.endswith("/"):
        u = u[:-1]
    u = u.replace("&amp;", "&")
    return u


def gather_urls(*texts: str) -> list[str]:
    seen: list[str] = []
    for text in texts:
        for raw in URL_RE.findall(text):
            u = normalise_url(raw)
            if u not in seen:
                seen.append(u)
    return seen


def oembed_ok(url: str) -> bool:
    """X blocks some automated clients with 403; its public oEmbed endpoint is the
    accessible verification path for the same post/profile. See C23."""
    if "x.com/" not in url and "twitter.com/" not in url:
        return False
    endpoint = "https://publish.twitter.com/oembed?url=" + url
    try:
        req = urllib.request.Request(
            endpoint,
            headers={"User-Agent": "Mozilla/5.0 (compatible; research-verifier/1.0)"},
            method="GET",
        )
        with urllib.request.urlopen(req, timeout=25) as resp:
            return 200 <= resp.status < 300
    except Exception:  # noqa: BLE001 - fallback only
        return False


def http_ok(url: str, attempts: int = 3) -> tuple[bool, str]:
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
        ),
        "Accept": "text/html,application/xhtml+xml,application/json,text/markdown;q=0.9,*/*;q=0.8",
    }
    last = ""
    for i in range(attempts):
        try:
            req = urllib.request.Request(url, headers=headers, method="GET")
            with urllib.request.urlopen(req, timeout=25) as resp:
                if 200 <= resp.status < 300:
                    return True, str(resp.status)
                last = f"HTTP {resp.status}"
        except urllib.error.HTTPError as exc:
            last = f"HTTP {exc.code}"
            if exc.code == 403 and oembed_ok(url):
                return True, "HTTP 200 via X oEmbed"
            if exc.code in (403, 429) and attempts > 1:
                time.sleep(2 * (i + 1))
                continue
            break
        except Exception as exc:  # noqa: BLE001 - report the reason
            last = type(exc).__name__ + ": " + str(exc)[:160]
            time.sleep(1.5 * (i + 1))
    return False, last


def word_count(text: str) -> int:
    return len(text.split())


def x_weighted_length(text: str) -> int:
    weighted = text
    for u in URL_RE.findall(text):
        weighted = weighted.replace(u, "x" * 23)
    return len(weighted)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--offline", action="store_true", help="skip HTTP checks")
    args = parser.parse_args()

    # 1. Required files
    for rel in REQUIRED_FILES:
        path = ROOT / rel
        check(f"file exists: {rel}", path.is_file() and path.stat().st_size > 0, "missing or empty")

    if failures:
        report()
        return 1

    report_md = read("report.md")
    timeline_md = read("timeline.md")
    ledger_md = read("source_ledger.md")
    claims_md = read("claim_verification.md")
    x_post = read("x_post.md").strip()
    limitations_md = read("limitations.md")
    submission_md = read("submission.md")

    # 2. Report length
    wc = word_count(report_md)
    check("report word count 1000-1500", 1000 <= wc <= 1500, f"got {wc}")

    # 3. Ledger parsing and category/access-date fields
    ledger = parse_ledger(ledger_md)
    check("ledger has >= 30 entries", len(ledger) >= 30, f"got {len(ledger)}")
    bad_categories = []
    missing_fields = []
    for cid, fields in ledger.items():
        cat = fields.get("Category", "").strip().lower()
        if cat not in CATEGORIES:
            bad_categories.append(f"{cid}={cat!r}")
        for required_field in ["Claim", "Source", "Publisher", "URL", "Publication date", "Access date", "Artifact/quote"]:
            if not fields.get(required_field):
                missing_fields.append(f"{cid}.{required_field}")
    check("ledger categories valid", not bad_categories, ", ".join(bad_categories))
    check("ledger fields complete", not missing_fields, ", ".join(missing_fields))

    # 4. Claim-to-ledger mapping
    cited_docs = {
        "report.md": report_md,
        "timeline.md": timeline_md,
        "claim_verification.md": claims_md,
    }
    dangling = []
    for name, text in cited_docs.items():
        for cid in set(re.findall(r"\[(C\d{2})\]", text)):
            if cid not in ledger:
                dangling.append(f"{name}:{cid}")
    check("no dangling claim references", not dangling, ", ".join(sorted(dangling)))

    referenced = set()
    for text in [report_md, timeline_md, claims_md]:
        referenced.update(re.findall(r"\[(C\d{2})\]", text))
    unused = sorted(set(ledger) - referenced, key=lambda x: int(x[1:]))
    check("every ledger entry is referenced", not unused, ", ".join(unused))

    # 5. Timeline date and status labels
    rows = []
    for line in timeline_md.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 5 and cells[0].startswith("2026-"):
            rows.append(cells)
        elif len(cells) >= 5 and cells[0].lower() == "roadmap":
            rows.append(cells)
    check("timeline has >= 15 dated/roadmap rows", len(rows) >= 15, f"got {len(rows)}")
    bad_dates, bad_status = [], []
    for cells in rows:
        label, status = cells[0], cells[2].lower()
        if label.startswith("2026-") and not re.fullmatch(r"2026-\d{2}-\d{2}", label):
            bad_dates.append(label)
        if status not in STATUSES:
            bad_status.append(f"{label}={status}")
    check("timeline dates are YYYY-MM-DD", not bad_dates, ", ".join(bad_dates))
    check("timeline statuses valid", not bad_status, ", ".join(bad_status))

    # 6. Unrelated identity exclusion
    claims_lower = claims_md.lower()
    check(
        "exclusion section names the React Native library",
        "react native" in claims_lower and "uni-stack/uniwind" in claims_lower,
        "missing explicit exclusion",
    )
    check(
        "exclusion uses the word 'excluded' or 'not the subject'",
        "excluded" in claims_lower or "not the subject" in claims_lower,
        "no explicit exclusion label",
    )
    bad_merge = re.search(
        r"uniwind insurance (?:is|was) (?:a |the )?(react native|tailwind|styling library)",
        report_md,
        re.I,
    )
    check("report does not merge the two identities", bad_merge is None, bad_merge.group(0) if bad_merge else "")
    check(
        "report states the subject is distinct from the RN library",
        re.search(r"unrelated|must not be merged|not the react native", report_md, re.I) is not None,
        "no distinction statement",
    )

    # 7. X post constraints
    raw_len = len(x_post)
    weighted_len = x_weighted_length(x_post)
    check("X post raw length <= 280", raw_len <= 280, f"got {raw_len}")
    check("X post weighted length <= 280", weighted_len <= 280, f"got {weighted_len}")
    x_urls = gather_urls(x_post)
    check("X post has at least 2 URLs", len(x_urls) >= 2, f"got {len(x_urls)}")
    ledger_urls = gather_urls(ledger_md)
    missing_x_urls = [u for u in x_urls if u not in ledger_urls]
    check("every X post URL is in the ledger", not missing_x_urls, ", ".join(missing_x_urls))
    check("X post has no placeholders", PLACEHOLDERS.search(x_post) is None, "placeholder text found")
    check("X post has no investment hype", INVESTMENT_HYPE.search(x_post) is None, "hype language found")
    check(
        "X post is not an investment recommendation",
        re.search(r"\b(buy|invest|ape|long|short)\b", x_post, re.I) is None,
        "recommendation-like verb found",
    )
    check("X post claim map exists", "X post claim map" in claims_md, "missing section")

    # 8. Unsupported-claim scan across report and limitations
    combined = report_md + "\n" + limitations_md
    check("no investment hype in report", INVESTMENT_HYPE.search(combined) is None, "hype language found")
    check("no placeholder text in report", PLACEHOLDERS.search(combined) is None, "placeholder text found")
    check(
        "report carries the not-licensed qualifier",
        "not a licensed insurance product" in combined.lower() or "not licensed" in combined.lower(),
        "missing qualifier",
    )
    check(
        "no unsourced 'confirmed partnership' claim",
        re.search(r"\b(confirmed|announced) partnership\b", combined, re.I) is None,
        "partnership claim without source",
    )
    check(
        "no doxxing detail or personal identification",
        re.search(r"\b(home address|phone number|passport|national id|residence)\b", combined, re.I) is None,
        "possible personal data",
    )

    # 9. Access dates
    access_dates = ledger_md.count("2026-12-10")
    check("ledger access date on every entry", access_dates >= len(ledger), f"{access_dates} for {len(ledger)} entries")
    check("limitations states access date", "2026-12-10" in limitations_md, "missing access date")

    # 10. Submission bundle references tests and repo
    check("submission names the repository", "github.com/parksiihu7/" in submission_md, "repo URL missing")
    check("submission reports test result", "verify.py" in submission_md, "test reference missing")

    # 11. HTTP status for every cited URL (network)
    if args.offline:
        passes.append("HTTP checks skipped (--offline)")
    else:
        urls = gather_urls(ledger_md, x_post)
        # de-duplicate while preserving order
        bad = []
        for u in urls:
            ok, detail = http_ok(u)
            if not ok:
                bad.append(f"{u} -> {detail}")
        check(f"all {len(urls)} cited URLs return HTTP 200", not bad, "; ".join(bad[:8]))

    report()
    return 0 if not failures else 1


def report() -> None:
    print(f"PASS {len(passes)}")
    for item in passes:
        print("  ok  " + item)
    if failures:
        print(f"FAIL {len(failures)}")
        for item in failures:
            print("  !!  " + item)
    else:
        print("FAIL 0")
        print("ALL CHECKS PASSED")


if __name__ == "__main__":
    sys.exit(main())
