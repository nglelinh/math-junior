---
layout: thtt_article
title: "Tình huống bất ngờ & Giải đáp bài «Tìm chín số nguyên dương»"
slug: "10-giai-tri-toan-hoc-tinh-huong-bat-ngo"
section: "Giải trí toán học"
author: "Đan Quỳnh (và theo Dạy và học ngày nay)"
issue: 365
month: "11"
year: 2007
magazine_pages: "29, 31"
pages: "29, 31"
lang: vi
permalink: /thtt/365/10-giai-tri-toan-hoc-tinh-huong-bat-ngo/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/365/photos/banner-giai-tri.webp' | relative_url }}" alt="Chuyên mục Giải trí toán học">
</figure>

## Tình huống bất ngờ

Một người chồng trước khi qua đời để lại di chúc cho người vợ đang mang thai: nếu sinh con trai thì chia cho con trai $\dfrac{2}{3}$ tài sản và vợ giữ $\dfrac{1}{3}$; nếu sinh con gái thì chia cho con gái $\dfrac{1}{3}$ tài sản và vợ giữ $\dfrac{2}{3}$.

Bất ngờ xảy ra khi người vợ sinh đôi cả một trai lẫn một gái. Ba người đã nêu ra ba phương án chia gia tài dựa theo ý nguyện của người quá cố:
1. Một nhà xã hội học quen với việc chia tỉ lệ;
2. Một phụ nữ cho rằng cần bảo vệ quyền lợi người mẹ trẻ;
3. Một nhà thần học đặc biệt chú ý đến thời khắc sinh nở.

Hãy đặt mình vào vị trí mỗi người để suy đoán ba phương án chia gia tài đó: trong từng phương án, người mẹ, con trai và con gái được hưởng bao nhiêu phần tài sản? *(Theo Dạy và học ngày nay)*

---

## Giải đáp bài: Tìm chín số nguyên dương *(Đề đăng trên THTT số 362, tháng 8/2007)*

Xét bảng $3 \times 3$ gồm chín số nguyên dương phân biệt:

| $a$ | $d$ | $k$ |
| :---: | :---: | :---: |
| $b$ | $e$ | $m$ |
| $c$ | $f$ | $n$ |

Theo giả thiết:
- $a, b, c, d, e, f, k, m, n$ đôi một phân biệt (1);
- $a^2 + bc = d^2 + ef = k^2 - mn = x^2$ (2);
- $abc = def = kmn = adk = bem = cfn = 120$ (3).

Từ (2) và (3) suy ra:

$$a^2 + \frac{120}{a} = d^2 + \frac{120}{d} \Rightarrow a^2 - d^2 = \frac{120(a - d)}{ad} \Rightarrow (a + d)ad = 120. \quad (4)$$

Giả sử $a < d$. Khi đó $a^2 < ad$ và $2a < a + d$, nên từ (4) có $2a^3 < 120 \Rightarrow a < 4$.
- Với $a = 1$: $10 \cdot 11 < d(d + 1) = 120 < 11 \cdot 12$, không có nghiệm nguyên $d$.
- Với $a = 2$: $6 \cdot 8 < d(d + 2) = 60 < 7 \cdot 9$, không có nghiệm nguyên $d$.
- Vậy chỉ có thể $a = 3 \Rightarrow d = 5$, và từ (3) có $k = \dfrac{120}{ad} = 8$.

Từ (1) và (3) có $mn = 15 = 1 \cdot 15$ (vì $3, 5$ đã dùng). Giả sử $m = 1, n = 15$; khi đó từ (3) có $cf = 8 = 2 \cdot 4$:
- Với $c = 2, f = 4 \Rightarrow b = 20, e = 6$ (Bảng 2).
- Với $c = 4, f = 2 \Rightarrow b = 10, e = 12$ (Bảng 3).

**Bảng 2:**

| $3$ | $5$ | $8$ |
| :---: | :---: | :---: |
| $20$ | $6$ | $1$ |
| $2$ | $4$ | $15$ |

**Bảng 3:**

| $3$ | $5$ | $8$ |
| :---: | :---: | :---: |
| $10$ | $12$ | $1$ |
| $4$ | $2$ | $15$ |

Đổi chỗ $m, n$ (tức hoán vị hàng 2 và hàng 3) được thêm 2 bảng nữa. Đổi vai trò $a$ và $d$ (tức hoán vị cột 1 và cột 2) của 4 bảng trên, ta thu được tất cả **8 nghiệm**. $\square$

*Nhận xét (Đan Quỳnh):* Lời giải trên không cần dùng đến điều kiện $x^2$. Các bạn có lập luận ngắn gọn và chỉ ra đủ 8 nghiệm: Vũ Thị Thêu (Bắc Ninh), Nguyễn Mạnh Quân (Hà Tây), Lưu Ngọ (Thanh Hóa), Phạm Hồng Cảnh (Nghệ An), Lương Xuân Huy (Hưng Yên), Trần Văn Hạnh (Hải Dương).
