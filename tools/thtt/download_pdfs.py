#!/usr/bin/env python3
"""
Tải hàng loạt PDF Tạp chí Toán học và Tuổi trẻ về thư mục cục bộ (tools/thtt/pdfs/, đã được gitignore).
Tương thích mọi phiên bản Python/gdown (ưu tiên tải trực tiếp bằng requests kèm resourcekey & confirm=t,
tự động fallback sang gdown không dùng tham số fuzzy).

Cách dùng:
  python3 tools/thtt/download_pdfs.py --year 1999
  python3 tools/thtt/download_pdfs.py --issues 259-270
  python3 tools/thtt/download_pdfs.py --all --delay 3.0
"""
import argparse
import json
import sys
import time
import urllib.parse
from pathlib import Path

import requests

BASE_DIR = Path(__file__).parent
MANIFEST_PATH = BASE_DIR / "manifest.json"
PDF_DIR = BASE_DIR / "pdfs"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
}


def is_valid_pdf(path: Path) -> bool:
    if not path.exists() or path.stat().st_size < 1024:
        return False
    with path.open("rb") as f:
        return f.read(5) == b"%PDF-"


def build_direct_drive_url(file_id: str, resourcekey: str | None) -> str:
    params = {
        "id": file_id,
        "export": "download",
        "confirm": "t",
    }
    if resourcekey:
        params["resourcekey"] = resourcekey
    return "https://drive.usercontent.google.com/download?" + urllib.parse.urlencode(params)


def download_via_requests(session: requests.Session, file_id: str, resourcekey: str | None, tmp_path: Path) -> bool:
    url = build_direct_drive_url(file_id, resourcekey)
    with session.get(url, headers=HEADERS, stream=True, timeout=60, allow_redirects=True) as resp:
        resp.raise_for_status()
        with tmp_path.open("wb") as f:
            for chunk in resp.iter_content(chunk_size=65536):
                if chunk:
                    f.write(chunk)
    return is_valid_pdf(tmp_path)


def download_via_gdown(file_id: str, resourcekey: str | None, tmp_path: Path) -> bool:
    try:
        import gdown
    except ImportError:
        return False
    params = {"id": file_id}
    if resourcekey:
        params["resourcekey"] = resourcekey
    uc_url = "https://drive.google.com/uc?" + urllib.parse.urlencode(params)
    # Không truyền fuzzy=True để tương thích cả gdown cũ trên conda
    gdown.download(url=uc_url, output=str(tmp_path), quiet=False)
    return is_valid_pdf(tmp_path)


def download_one(session: requests.Session, item: dict, out_path: Path) -> bool:
    if item["host"] != "google_drive":
        print(f"  [SKIP] Số {item['issue']} dùng host {item['host']} — tải thủ công tại: {item['url']}")
        return False

    file_id = item.get("file_id")
    if not file_id:
        print(f"  [SKIP] Số {item['issue']} không tìm thấy file_id trong manifest")
        return False

    resourcekey = item.get("resourcekey")
    tmp_path = out_path.with_suffix(".pdf.part")
    if tmp_path.exists():
        tmp_path.unlink()

    # 1) Thử tải trực tiếp qua drive.usercontent.google.com (nhanh, ổn định, giữ resourcekey)
    try:
        if download_via_requests(session, file_id, resourcekey, tmp_path):
            tmp_path.rename(out_path)
            return True
    except Exception:
        pass

    if tmp_path.exists():
        tmp_path.unlink()

    # 2) Fallback sang gdown tương thích mọi phiên bản
    try:
        if download_via_gdown(file_id, resourcekey, tmp_path):
            tmp_path.rename(out_path)
            return True
    except Exception as e:
        print(f"  -> Fallback gdown lỗi: {e}")

    if tmp_path.exists():
        tmp_path.unlink()
    return False


def filter_issues(issues, args):
    selected = issues
    if args.year:
        selected = [x for x in selected if x.get("year") == args.year]
    if args.issues:
        wanted = set()
        for part in args.issues.split(","):
            part = part.strip()
            if "-" in part:
                a, b = part.split("-", 1)
                wanted.update(range(int(a), int(b) + 1))
            else:
                wanted.add(int(part))
        selected = [x for x in selected if x.get("issue_num") in wanted]
    return selected


def main():
    parser = argparse.ArgumentParser(description="Tải PDF THTT về máy cục bộ (không commit lên Git)")
    parser.add_argument("--year", type=int, help="Lọc theo năm xuất bản (vd: 1999)")
    parser.add_argument("--issues", type=str, help="Lọc theo số báo (vd: 259 hoặc 259-270 hoặc 259,260)")
    parser.add_argument("--all", action="store_true", help="Tải toàn bộ danh mục trong manifest.json")
    parser.add_argument("--delay", type=float, default=2.5, help="Thời gian nghỉ giữa các file (giây)")
    args = parser.parse_args()

    if not (args.year or args.issues or args.all):
        parser.error("Cần truyền ít nhất một trong các tham số: --year, --issues hoặc --all")

    if not MANIFEST_PATH.exists():
        print("Chưa có manifest.json. Hãy chạy: python3 tools/thtt/crawl_manifest.py", file=sys.stderr)
        sys.exit(1)

    data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    targets = filter_issues(data["issues"], args)
    PDF_DIR.mkdir(parents=True, exist_ok=True)

    session = requests.Session()
    ok = skipped = failed = 0
    for idx, item in enumerate(targets, 1):
        fname = f"thtt-{item['issue']}.pdf"
        out_path = PDF_DIR / fname
        if is_valid_pdf(out_path):
            skipped += 1
            continue

        print(f"[{idx}/{len(targets)}] Đang tải Số {item['issue']} ({item.get('year')})...")
        try:
            if download_one(session, item, out_path):
                ok += 1
                print(f"  -> OK: {out_path.name} ({out_path.stat().st_size // 1024} KB)")
            else:
                failed += 1
                print(f"  -> LỖI: Không tải được PDF hợp lệ cho Số {item['issue']}")
        except Exception as e:
            failed += 1
            print(f"  -> LỖI ({item['issue']}): {e}")

        if idx < len(targets):
            time.sleep(args.delay)

    print(f"\nHoàn tất: tải mới {ok}, đã có sẵn {skipped}, lỗi/bỏ qua {failed}.")


if __name__ == "__main__":
    main()
