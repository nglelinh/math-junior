#!/usr/bin/env python3
"""
Quét danh mục toàn bộ các số Tạp chí Toán học và Tuổi trẻ từ trang Blog Toán (Lê Trung Kiên)
và xuất ra file tools/thtt/manifest.json để phục vụ tải PDF ở máy cục bộ.
"""
import json
import re
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from bs4 import BeautifulSoup

SOURCE_URL = "https://sites.google.com/site/letrungkienmath/bao-toan-hoc-va-tuoi-tre"
USER_AGENT = "Mozilla/5.0 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)"


def parse_drive_url(href: str):
    m_id = re.search(r"/d/([A-Za-z0-9_-]+)", href)
    if not m_id:
        m_id = re.search(r"[?&]id=([A-Za-z0-9_-]+)", href)
    m_rk = re.search(r"[?&]resourcekey=([^&]+)", href)
    return (m_id.group(1) if m_id else None), (m_rk.group(1) if m_rk else None)


def crawl():
    req = urllib.request.Request(SOURCE_URL, headers={"User-Agent": USER_AGENT})
    raw_html = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", errors="replace")
    soup = BeautifulSoup(raw_html, "html.parser")

    issues = []
    seen_urls = set()
    current_year = None

    for elem in soup.find_all(["h1", "h2", "h3", "p", "div", "span", "a"]):
        if elem.name != "a":
            txt = " ".join(elem.get_text(" ", strip=True).split())
            m_yr = re.search(r"(?:năm|Năm)\s+(19\d{2}|20\d{2})\b", txt)
            if m_yr and len(txt) < 80:
                current_year = int(m_yr.group(1))
            continue

        href = elem.get("href", "").strip()
        if not href or href in seen_urls:
            continue
        if "drive.google.com" not in href and "mediafire.com" not in href:
            continue
        seen_urls.add(href)

        label = " ".join(elem.get_text(" ", strip=True).split())
        m_num = re.search(r"(\d{3}(?:\+\d{3})?)", label)
        issue_str = m_num.group(1) if m_num else label
        issue_num = int(issue_str.split("+")[0]) if m_num else None

        month = None
        prev_txt = str(elem.previous_sibling or "")
        m_mo = re.search(r"[Tt]h[áa]ng\s*(\d{1,2})", prev_txt)
        if not m_mo:
            m_mo = re.search(r"[Tt]h[áa]ng\s*(\d{1,2})", label)
        if m_mo:
            mo_val = int(m_mo.group(1))
            if 1 <= mo_val <= 12:
                month = mo_val

        host = "google_drive" if "drive.google.com" in href else "mediafire"
        file_id, resourcekey = parse_drive_url(href) if host == "google_drive" else (None, None)

        issues.append({
            "issue": issue_str,
            "issue_num": issue_num,
            "year": current_year,
            "month": month,
            "label": label,
            "host": host,
            "file_id": file_id,
            "resourcekey": resourcekey,
            "url": href,
        })

    issues.sort(key=lambda x: (x["issue_num"] if x["issue_num"] is not None else 9999, x["issue"]))

    out = {
        "source_url": SOURCE_URL,
        "crawled_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "total_issues": len(issues),
        "google_drive_count": sum(1 for i in issues if i["host"] == "google_drive"),
        "mediafire_count": sum(1 for i in issues if i["host"] == "mediafire"),
        "issues": issues,
    }

    out_path = Path(__file__).parent / "manifest.json"
    out_path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Saved {len(issues)} issues to {out_path}")


if __name__ == "__main__":
    crawl()
