---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp «Một bài toán tình cờ» (Số 460) & Xác suất âm!"
slug: 14-sai-lam-o-dau-xac-suat-am
section: "Sai lầm ở đâu?"
author: "Kihivi & Nguyễn Văn Xá (GV THPT Yên Phong Số 2, Bắc Ninh)"
issue: 464
month: "02"
year: 2016
magazine_pages: "39"
pages: [41]
lang: vi
permalink: /thtt/464/14-sai-lam-o-dau-xac-suat-am/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/464/photos/header-sailamodau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Một bài toán tình cờ
*(Đề đăng trên TH&TT số 460, tháng 10 năm 2015)*

**Nhận xét.** Sai lầm trong lời giải của bạn học sinh là việc sử dụng ẩn phụ $t = \tan x$ mà không xét tới trường hợp $\cos x = 0$ có là nghiệm của phương trình đã cho hay không!

**Lời giải đúng.** Giải phương trình:

$$2\tan 2x + 2\sin 2x = 3\cot x \qquad (*)$$

ĐKXĐ: $\begin{cases} \cos 2x \ne 0 \\ \sin x \ne 0 \end{cases} \Leftrightarrow \begin{cases} x \ne m\pi \\ x \ne \dfrac{\pi}{4} + \dfrac{n\pi}{2} \end{cases}$ $(m, n \in \mathbb{Z})$.

- Với $x = \dfrac{\pi}{2} + k\pi,\; k \in \mathbb{Z}$: thoả mãn $(*)$.
- Với $x \ne \dfrac{\pi}{2} + k\pi,\; k \in \mathbb{Z}$ $(1)$, đặt $\tan x = t$. Suy ra:

$$\tan 2x = \frac{2t}{1 - t^2},\quad \sin 2x = \frac{2t}{1 + t^2},\quad \cot x = \frac{1}{t}.$$

Khi đó: $(*) \Leftrightarrow 2 \cdot \dfrac{2t}{1 - t^2} + 2 \cdot \dfrac{2t}{1 + t^2} = 3 \cdot \dfrac{1}{t}$.

Quy đồng hai vế rồi khử mẫu ta được:

$$3t^4 + 8t^2 - 3 = 0 \Leftrightarrow t = \pm\frac{1}{\sqrt{3}}$$

hay $\tan x = \pm\dfrac{1}{\sqrt{3}} \Leftrightarrow x = \pm\dfrac{\pi}{6} + k\pi,\; k \in \mathbb{Z}$: thoả mãn ĐK $(1)$ và ĐKXĐ.

Vậy nghiệm của phương trình đã cho là:

$$x = \frac{\pi}{2} + k\pi \quad \text{hoặc} \quad x = \pm\frac{\pi}{6} + k\pi \quad (k \in \mathbb{Z}).$$

*Nhận xét.* Trong các bài gửi về, có $2$ bạn không phát hiện được sai lầm. Các bạn đã tìm đúng sai lầm và có lời giải đúng: *Lâm Vũ Tuấn* (Nam Định), *Nguyễn Hải Yến* (Hà Nội), *Dương Hồng Sơn, Nguyễn Việt Đức, Nguyễn Mạnh Hiệp* (Hưng Yên), *Vũ Hữu Tùng* (Thanh Hóa), *Bùi Văn Bảo* (Nghệ An).

*Kihivi*

---

## Xác suất âm!

**Bài toán.** Cho $15$ viên bi có cùng kích thước, trong đó có $4$ viên bi đỏ, $5$ viên bi trắng, $6$ viên bi vàng. Người ta chọn ngẫu nhiên $4$ viên bi từ $15$ viên bi đó. Tính xác suất để $4$ viên bi lấy ra không có đủ $3$ màu.

**Lời giải.** Số phần tử của không gian mẫu là

$$n(\Omega) = C_{15}^4 = 1365.$$

Gọi $A$ là biến cố cần tính xác suất. Khi đó $\overline{A}$ là biến cố: *"4 viên bi được chọn ra có đủ cả 3 màu"*.

Để chọn ra $4$ viên bi từ $15$ viên bi đã cho sao cho có cả $3$ loại màu được chọn, ta làm theo hai bước:
- *Bước 1:* Chọn ra $3$ viên bi: $1$ bi đỏ, $1$ bi trắng, $1$ bi vàng, có $C_4^1 C_5^1 C_6^1 = 120$ cách chọn.
- *Bước 2:* Chọn ra $1$ viên bi tùy ý từ $12$ viên bi còn lại, có $12$ cách chọn.

Theo quy tắc nhân, số phần tử của $\overline{A}$ là $n(\overline{A}) = 120 \cdot 12 = 1440$.

Ta có: $P(\overline{A}) = \dfrac{n(\overline{A})}{n(\Omega)} = \dfrac{1440}{1365} = \dfrac{96}{91}$.

Vậy: $P(A) = 1 - P(\overline{A}) = 1 - \dfrac{96}{91} = -\dfrac{5}{91} < 0$.

*Bạn có biết lời giải trên sai ở đâu không?*

*Nguyễn Văn Xá (GV THPT Yên Phong Số 2, Bắc Ninh)*
