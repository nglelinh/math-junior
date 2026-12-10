#!/usr/bin/env python3
"""
Tiền xử lý 1 file PDF scan THTT: tách từng trang thành PNG sạch (cắt bỏ dải watermark URL ở mép trên)
và cắt sẵn cột trái / cột phải vào tools/thtt/work/<số>/ (đã được gitignore).

Cách dùng:
  python3 tools/thtt/preprocess.py tools/thtt/pdfs/thtt-259.pdf --issue 259
"""
import argparse
from pathlib import Path
import pypdf


def main():
    parser = argparse.ArgumentParser(description="Tách trang & cột từ file PDF scan THTT")
    parser.add_argument("pdf_path", type=Path, help="Đường dẫn tới file PDF cục bộ")
    parser.add_argument("--issue", required=True, help="Số báo (vd: 259)")
    parser.add_argument("--top-crop", type=int, default=38, help="Số pixel cắt mép trên để bỏ watermark")
    args = parser.parse_args()

    out_dir = Path(__file__).parent / "work" / str(args.issue)
    (out_dir / "pages").mkdir(parents=True, exist_ok=True)
    (out_dir / "columns").mkdir(parents=True, exist_ok=True)

    reader = pypdf.PdfReader(str(args.pdf_path))
    print(f"PDF có {len(reader.pages)} trang. Xuất vào {out_dir}...")
    for i, page in enumerate(reader.pages, 1):
        imgs = list(page.images)
        if not imgs:
            print(f"  Trang {i}: không có ảnh nhúng")
            continue
        im = imgs[0].image.convert("RGB")
        w, h = im.size
        clean = im.crop((0, min(args.top_crop, h // 10), w, h))
        clean.save(out_dir / "pages" / f"p{i:02d}.png")
        cw, ch = clean.size
        clean.crop((0, 0, cw // 2 + 25, ch)).save(out_dir / "columns" / f"p{i:02d}_L.png")
        clean.crop((cw // 2 - 25, 0, cw, ch)).save(out_dir / "columns" / f"p{i:02d}_R.png")
    print("Hoàn tất tách trang và cột.")


if __name__ == "__main__":
    main()
