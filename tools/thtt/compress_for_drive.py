#!/usr/bin/env python3
"""
Nén gọn các file PDF scan THTT có dung lượng > 9.5 MB xuống ~4–7 MB (vẫn cực rõ để OCR/đọc công thức)
để đồng bộ lên Google Drive và tải về sandbox không bị giới hạn 10 MB/file.

Cách dùng:
  python3 tools/thtt/compress_for_drive.py --input tools/thtt/pdfs --output tools/thtt/pdfs_web
  # Sau đó upload thư mục pdfs_web/ lên Google Drive.
"""
import argparse
import io
import shutil
from pathlib import Path
import pypdf
from PIL import Image


def compress_pdf(src: Path, dst: Path, max_dim: int = 1250, quality: int = 72) -> bool:
    reader = pypdf.PdfReader(str(src))
    pil_pages = []
    for page in reader.pages:
        imgs = list(page.images)
        if not imgs:
            continue
        im = imgs[0].image.convert("RGB")
        if max(im.size) > max_dim:
            im.thumbnail((max_dim, max_dim), Image.Resampling.LANCZOS)
        pil_pages.append(im)
    if not pil_pages:
        return False
    pil_pages[0].save(
        str(dst),
        "PDF",
        resolution=120.0,
        save_all=True,
        append_images=pil_pages[1:],
        quality=quality,
        optimize=True,
    )
    return True


def main():
    parser = argparse.ArgumentParser(description="Nén các PDF > 9.5 MB xuống dưới 10 MB để đồng bộ Drive")
    parser.add_argument("--input", type=Path, default=Path("tools/thtt/pdfs"), help="Thư mục PDF gốc")
    parser.add_argument("--output", type=Path, default=Path("tools/thtt/pdfs_compact"), help="Thư mục PDF đã nén")
    parser.add_argument("--limit-mb", type=float, default=9.5, help="Ngưỡng dung lượng MB cần nén")
    args = parser.parse_args()

    args.output.mkdir(parents=True, exist_ok=True)
    limit_bytes = int(args.limit_mb * 1024 * 1024)

    copied = compressed = skipped = 0
    for pdf in sorted(args.input.glob("*.pdf")):
        dst = args.output / pdf.name
        if dst.exists() and dst.stat().st_size <= limit_bytes:
            skipped += 1
            continue
        if pdf.stat().st_size <= limit_bytes:
            shutil.copy2(pdf, dst)
            copied += 1
            continue
        ok = compress_pdf(pdf, dst, max_dim=1250, quality=72)
        if ok and dst.stat().st_size > limit_bytes:
            # Nếu vẫn > 9.5 MB (số báo dày > 40 trang), nén thêm 1 nấc nhẹ
            compress_pdf(pdf, dst, max_dim=1050, quality=62)
        if ok:
            compressed += 1
            print(f"[OK] {pdf.name}: {pdf.stat().st_size/1e6:.1f} MB -> {dst.stat().st_size/1e6:.1f} MB")

    print(f"\nHoàn tất: nén {compressed} file, giữ nguyên {copied} file, bỏ qua {skipped} file.")


if __name__ == "__main__":
    main()
