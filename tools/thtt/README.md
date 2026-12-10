# Bộ công cụ số hóa Tạp chí Toán học và Tuổi trẻ (THTT)

Bộ script hỗ trợ tải PDF lưu cục bộ (không đưa lên GitHub), tiền xử lý trang scan và kiểm tra chất lượng bản số hóa cho chuyên mục **Tạp chí THTT** trên `math-junior`.

## Quy tắc bắt buộc
- **Không bao giờ commit file `.pdf` lên GitHub.** Mọi file `*.pdf`, `tools/thtt/pdfs/` và `tools/thtt/work/` đã được chặn trong `.gitignore`.
- Chỉ commit các tệp **Markdown + LaTeX** (`thtt/<số>/*.md`), **hình vector SVG** (`public/thtt/<số>/figures/*.svg`), **ảnh tư liệu WebP** (`public/thtt/<số>/photos/*.webp`) và danh mục `_data/thtt_issues.yml`.

## Quy trình sử dụng trên máy cá nhân

```bash
# 1. Cài thư viện Python cần thiết
pip install beautifulsoup4 gdown pypdf pillow

# 2. Cập nhật danh mục 447 số báo từ Blog Toán (Lê Trung Kiên)
python3 tools/thtt/crawl_manifest.py

# 3. Tải PDF cục bộ theo năm hoặc dải số báo (tự giữ resourcekey & resume)
python3 tools/thtt/download_pdfs.py --year 1999
python3 tools/thtt/download_pdfs.py --issues 259-270

# 4. Tách trang sạch (bỏ watermark mép trên) & tách cột để số hóa
python3 tools/thtt/preprocess.py tools/thtt/pdfs/thtt-259.pdf --issue 259

# 5. Kiểm tra chất lượng (LaTeX, SVG, link ảnh, không có PDF trong Git)
python3 tools/thtt/qa_check.py
```
